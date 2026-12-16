#!/usr/bin/env python3
"""중고 최저가 찾기 — 당근마켓·번개장터·중고나라 통합 검색 앱.

실행: python3 app.py  →  브라우저에서 http://localhost:8000
파이썬 표준 라이브러리만 사용한다.
"""
import argparse
import concurrent.futures
import json
import re
import statistics
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import scam

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
TIMEOUT = 15
HERE = Path(__file__).resolve().parent

# 판매글이 아닌 '삽니다'·'교환 원해요' 글을 거르는 기본 단어
BUYING_WORDS = ["구합니다", "구해요", "구매합니다", "삽니다", "매입", "구함", "사요",
                "교환 원", "교환원", "[교환]", "교환만", "교환 구", "교환구",
                "구매)", "[구매]", "(구매)", "구매합니다"]


def http_get(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read().decode("utf-8", errors="replace")


def to_int(v):
    try:
        return int(float(str(v).replace(",", "")))
    except (TypeError, ValueError):
        return None


# ───────────────────────── 번개장터 ─────────────────────────
PRICE_PAGES = 3
# 시세가 이보다 낮은 값싼 생활용품은 '부품·액세서리 초저가(의심)' 판정을 하지 않는다
SUSPECT_MIN_MEDIAN = 50000
FREE_MAX = 1000          # 이 금액 이하는 '나눔'이라고 적힌 글만 남긴다 (1원·100원 미끼글 제거)
_FREE_RE = re.compile(r"나눔(?!\s*(?:안|불가|x|X|아님))")


def price_ok(it):
    """1,000원 이하는 제목·본문에 '나눔'이 있을 때만 통과. 통과한 글은 tag='나눔' 대상."""
    p = it.get("price")
    if p is None or p < 0:
        return False
    if p > FREE_MAX:
        return True
    return bool(_FREE_RE.search(it.get("title", "") + " " + (it.get("_desc") or "")))  # 낮은가격순으로 더 볼 페이지 수 (번개장터·중고나라)


def _bunjang_page(q, sort, cursor=None, min_price=None):
    params = {"policyKey": "pw.product.keyword", "q": q, "sort": sort, "size": 60}
    if min_price:
        params["minPrice"] = int(min_price)
    if cursor:
        params["cursor"] = cursor
    data = json.loads(http_get("https://api.bunjang.co.kr/api/search/v8/web/search?"
                               + urllib.parse.urlencode(params)))
    grid = (data.get("data", {}).get("responses", {}).get("mainGrid", {})
            .get("searchResponse", {}))
    items = []
    for p in grid.get("data", []):
        if p.get("type") != "PRODUCT" or p.get("ad"):
            continue
        img = (p.get("productImage") or "").replace("{res}", "400")
        items.append({
            "site": "bunjang",
            "title": p.get("name", ""),
            "price": to_int(p.get("price")),
            "image": img,
            "url": f"https://m.bunjang.co.kr/products/{p['pid']}",
            "key": str(p["pid"]),
            "location": "",
            "time": p.get("updatedAt", ""),
            "status": "판매중" if p.get("status") == "SELLING" else "예약/완료",
        })
    return items, grid.get("nextCursor")


def search_bunjang(q):
    """정확도순 1페이지 (시세 계산용 표본)."""
    items, _ = _bunjang_page(q, "score")
    for it in items:
        it["_sample"] = True
    return items


def cheap_bunjang(q, min_price):
    """부품 기준선 이상 가격만 낮은가격순으로 여러 페이지 (최저가 탐색용)."""
    items, cursor = [], None
    for _ in range(PRICE_PAGES):
        page, cursor = _bunjang_page(q, "price_asc", cursor, min_price)
        items += page
        if not cursor:
            break
    return items


# ───────────────────────── 당근마켓 ─────────────────────────
def search_daangn(q):
    url = "https://www.daangn.com/kr/search/buy-sell/?" + urllib.parse.urlencode({"q": q})
    html = http_get(url)
    m = re.search(r'"buySellArticles":\[', html)
    if not m:
        return []
    arr, _ = json.JSONDecoder().raw_decode(html, m.end() - 1)
    status_map = {"Ongoing": "판매중", "Reserved": "예약중", "Closed": "판매완료"}
    items = []
    for a in arr:
        items.append({
            "site": "daangn",
            "title": a.get("title", ""),
            "price": to_int(a.get("price")),
            "image": a.get("thumbnail") or "",
            "url": "https://www.daangn.com" + a.get("href", ""),
            "key": a.get("href", ""),
            "_desc": a.get("content") or "",
            "_sample": True,
            "location": (a.get("region") or {}).get("name", ""),
            "time": a.get("boostedAt") or a.get("createdAt", ""),
            "status": status_map.get(a.get("status"), a.get("status", "")),
        })
    return items


# ───────────────────────── 중고나라 ─────────────────────────
def _joongna_page(q, sort=None, page=1, min_price=None):
    params = {k: v for k, v in {"sort": sort, "page": page if page > 1 else None,
                                "minPrice": int(min_price) if min_price else None}.items() if v}
    url = "https://web.joongna.com/search/" + urllib.parse.quote(q) + ("?" + urllib.parse.urlencode(params) if params else "")
    html = http_get(url)
    # Next.js RSC 조각(self.__next_f.push([1,"..."]))을 이어 붙여 원문 JSON을 복원
    chunks = re.findall(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)', html)
    payload = "".join(json.loads(c) for c in chunks)
    m = re.search(r'"totalSize":\d+,"searchStartDT":"[^"]*","items":\[', payload) \
        or re.search(r'"items":\[\{"seq"', payload)
    if not m:
        return []
    start = payload.index("[", m.end() - 1 if payload[m.end() - 1] == "[" else m.start())
    arr, _ = json.JSONDecoder().raw_decode(payload, start)
    state_map = {0: "판매중", 1: "예약중", 2: "판매완료", 3: "판매완료"}
    items = []
    for p in arr:
        if "seq" not in p:
            continue
        img = (p.get("url") or "").replace("size=150", "size=400")
        items.append({
            "site": "joongna",
            "title": p.get("title", ""),
            "price": to_int(p.get("price")),
            "image": img,
            "url": f"https://web.joongna.com/product/{p['seq']}",
            "key": str(p["seq"]),
            "location": p.get("mainLocationName") or "",
            "time": (p.get("sortDate") or "").replace(" ", "T") + "+09:00" if p.get("sortDate") else "",
            "status": state_map.get(p.get("state"), "판매중"),
        })
    return items


def search_joongna(q):
    """추천순 1페이지 (시세 계산용 표본)."""
    items = _joongna_page(q)
    for it in items:
        it["_sample"] = True
    return items


def cheap_joongna(q, min_price):
    """부품 기준선 이상 가격만 낮은가격순으로 여러 페이지를 동시에."""
    items = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=PRICE_PAGES) as ex:
        for f in [ex.submit(_joongna_page, q, "PRICE_ASC_SORT", p, min_price) for p in range(1, PRICE_PAGES + 1)]:
            items += f.result()
    return items


SITES = {"daangn": search_daangn, "bunjang": search_bunjang, "joongna": search_joongna}
# 당근 웹은 정렬·다음 페이지를 지원하지 않아 표본 검색만 한다
CHEAP = {"bunjang": cheap_bunjang, "joongna": cheap_joongna}


# ───────────────────────── 상세(판매자 정보) ─────────────────────────
def _rsc_payload(html):
    chunks = re.findall(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)', html)
    return "".join(json.loads(c) for c in chunks)


def detail_bunjang(pid):
    d = json.loads(http_get(f"https://api.bunjang.co.kr/api/pms/v1/products/{pid}/detail/web"))["data"]
    shop = d.get("shop") or {}
    return {
        "description": d.get("product", {}).get("description", ""),
        "seller": {
            "name": shop.get("name"), "join_date": shop.get("joinDate"),
            "reviews": shop.get("reviewCount"), "rating": shop.get("reviewRating"),
            "sales": shop.get("salesCount"), "official": bool(shop.get("isOfficialSeller")),
            "products": d.get("shopProductCount"),
            "meet": (d.get("product", {}).get("trade") or {}).get("inPerson"),
        },
    }


def detail_joongna(seq):
    p = _rsc_payload(http_get(f"https://web.joongna.com/product/{seq}"))
    i = p.find('"productSeq":' + str(seq))
    if i < 0:
        i = p.find('"productSeq":"%s"' % seq)
    obj = {}
    if i >= 0:
        obj, _ = json.JSONDecoder().raw_decode(p, p.rfind("{", 0, i))
    m = re.search(r'"aggregateRating":\{[^}]*"ratingValue":([\d.]+),"reviewCount":(\d+)', p)
    return {
        "description": obj.get("productDescription", ""),
        "seller": {
            "name": obj.get("nickName"),
            "reviews": int(m.group(2)) if m else 0,
            "rating": float(m.group(1)) if m else 0,
            "safe_pay": obj.get("isSafePayment"),
            "meet": (obj.get("tradeType") or {}).get("isMeet"),
        },
    }


def detail_daangn(href):
    html = http_get("https://www.daangn.com" + href)
    j = html.find('"seller":{"id"')
    seller = {}
    if j >= 0:
        o, _ = json.JSONDecoder().raw_decode(html, j + 9)
        seller = {"name": o.get("nickname"), "manner": o.get("score"),
                  "articles": len(o.get("articles") or [])}
    c = re.search(r'"content":("(?:[^"\\]|\\.)*")', html)
    return {"description": json.loads(c.group(1)) if c else "", "seller": seller}


DETAILS = {"daangn": detail_daangn, "bunjang": detail_bunjang, "joongna": detail_joongna}
_cache = {}


def get_detail(site, key):
    ck = (site, key)
    hit = _cache.get(ck)
    if hit and time.time() - hit[0] < 600:
        return hit[1]
    d = DETAILS[site](key)
    _cache[ck] = (time.time(), d)
    return d


# ───────────────────────── 가격 분석 ─────────────────────────
# 같은 이름의 다른 모델: 검색어에 없는데 제목에 있으면 다른 물건으로 본다
# ('아이폰 15 프로' 검색에 '프로맥스', '갤럭시 s24' 검색에 '울트라'가 섞이지 않게)
VARIANTS = [
    r"맥스|max",
    r"울트라|ultra",
    r"(?<!케어)(?<!케어 )플러스|(?<!care)(?<!care )plus|[a-z]\d{1,2}\+",
    r"미니(?!멀)|mini",
    r"라이트(?!닝|블루|그레이|그린|핑크|퍼플|골드|실버)|(?<![a-z])lite(?![a-z])",   # 라이트닝·라이트블루 등은 제외
    r"(?<![a-z])fe(?![a-z])",
    r"엣지|(?<![a-z])edge(?![a-z])",
]


def matches(q, title, desc=""):
    """검색어의 모든 단어가 제목에 들어 있는지(띄어쓰기·대소문자 무시).
    검색어에 없는 파생 모델명(맥스·울트라·플러스·미니 등)이 제목에 있으면 다른 모델로 보고 뺀다.
    desc(본문)를 주면: 단어가 제목에 없어도 본문에 있으면 인정한다. 단, 검색어 단어 중
    하나 이상은 제목에 있어야 한다. 파생 모델명 검사는 제목으로만 한다."""
    ql = q.lower()
    tl = title.lower()
    for v in VARIANTS:
        if re.search(v, tl) and not re.search(v, ql):
            return False
    dl = (desc or "").lower()

    def has(tok, text):
        if tok.isdigit():
            # '미니 6'이 '256GB'의 6에, '프로 2'가 'A2190'의 2에 걸리지 않도록 숫자 앞뒤를 확인
            # 날짜(21.1.15)·버전(15.2)의 숫자도 제외
            return re.search(r"(?<![\d.])" + re.escape(tok) + r"(?!\.?\d)", text) is not None
        return tok in re.sub(r"\s+", "", text)

    toks = ql.split()
    in_title = 0
    for tok in toks:
        if has(tok, tl):
            in_title += 1
            continue
        if not dl or not has(tok, dl):
            return False
    return not toks or in_title > 0


def matches_item(q, it):
    """매물 하나가 검색어와 맞는지 (제목 + 본문이 있으면 본문까지)"""
    return matches(q, it["title"], it.get("_desc") or "")


def merge_crossposts(items):
    """제목(기호·띄어쓰기 무시)과 가격이 같고 사이트가 다른 글을 하나로 합친다.
    대표 글에 also=[{site,url}]을 붙여 다른 곳에도 올라온 것을 알린다."""
    out, seen = [], {}
    for it in items:
        k = (re.sub(r"[^0-9a-z가-힣]", "", it["title"].lower()), it["price"])
        rep = seen.get(k)
        if rep is not None and rep["site"] != it["site"] \
                and all(o["site"] != it["site"] for o in rep.get("also", [])):
            rep.setdefault("also", []).append({"site": it["site"], "url": it["url"]})
            rep["_sample"] = rep.get("_sample") or it.get("_sample")
            continue
        seen.setdefault(k, it)
        out.append(it)
    return out


def analyze(q, sites, exclude, min_price, max_price, include_sold, strict=True, deep=36):
    results, errors = [], {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        futs = {ex.submit(SITES[s], q): s for s in sites if s in SITES}
        for f in concurrent.futures.as_completed(futs):
            s = futs[f]
            try:
                results.extend(f.result())
            except Exception as e:  # 한 사이트가 실패해도 나머지는 보여준다
                errors[s] = f"{type(e).__name__}: {e}"

    # 2단계: 표본으로 부품 기준선(시세의 35%)을 구하고, 그 이상 가격만 낮은가격순으로 더 본다.
    # 0원부터 보면 앞 페이지가 케이스·필름으로 채워져 본품 최저가에 닿지 못한다 (아이폰은 5페이지 내내 케이스).
    words0 = [w for w in exclude if w]
    sp = sorted(i["price"] for i in results if i["price"] and i["price"] > FREE_MAX
                and not any(w in i["title"] for w in words0) and (not strict or matches_item(q, i)))
    floor = 0
    if sp:
        m0 = statistics.median(sp)
        core0 = [p for p in sp if p >= m0 * 0.35]
        m1 = statistics.median(core0) if core0 else 0
        floor = int(m1 * 0.35) if m1 >= SUSPECT_MIN_MEDIAN else 0
    floor = max(floor, min_price or 0)
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
        futs = {ex.submit(CHEAP[s], q, floor): s for s in sites if s in CHEAP and s not in errors}
        for f in concurrent.futures.as_completed(futs):
            try:
                results.extend(f.result())
            except Exception as e:
                errors.setdefault(futs[f], f"낮은가격순 검색 실패 {type(e).__name__}: {e}")

    # 정확도순과 낮은가격순에 같은 매물이 겹치면 하나로 합친다 (표본 표시는 유지)
    uniq = {}
    for it in results:
        k = (it["site"], it["key"])
        if k in uniq:
            uniq[k]["_sample"] = uniq[k].get("_sample") or it.get("_sample")
        else:
            uniq[k] = it
    results = list(uniq.values())

    words = [w for w in exclude if w]
    counts = {s: 0 for s in sites}
    kept = []
    for it in results:
        p = it["price"]
        if not price_ok(it):
            continue
        if any(w in it["title"] for w in words):
            continue
        if strict and not matches_item(q, it):
            continue
        if not include_sold and it["status"] not in ("판매중", ""):
            continue
        if min_price and p < min_price:
            continue
        if max_price and p > max_price:
            continue
        kept.append(it)
        counts[it["site"]] = counts.get(it["site"], 0) + 1

    # 나눔(1,000원 이하)은 시세·통계 계산에서 뺀다
    prices = sorted(i["price"] for i in kept if i["price"] > FREE_MAX)
    # 시세는 정확도순 표본으로만 잡는다 (낮은가격순 결과가 섞이면 시세가 낮게 왜곡됨)
    sample = sorted(i["price"] for i in kept if i.get("_sample") and i["price"] > FREE_MAX) or prices
    median = statistics.median(sample) if sample else 0
    # 액세서리·박스 같은 초저가 글이 시세를 끌어내리지 않도록 한 번 더 걸러 중간값을 잡는다
    core = [p for p in sample if p >= median * 0.35]
    if core:
        median = statistics.median(core)
    for it in kept:
        ratio = it["price"] / median if median else 1
        it["ratio"] = round(ratio, 3)
        if it["price"] <= FREE_MAX:
            it["tag"] = "나눔"
        elif ratio < 0.35 and median >= SUSPECT_MIN_MEDIAN:
            it["tag"] = "의심"      # 부품·액세서리·미끼 가격일 가능성
        elif ratio <= 0.8:
            it["tag"] = "저렴"
        else:
            it["tag"] = ""
    kept.sort(key=lambda i: i["price"])
    # 시세 신뢰도: 본품 가격의 3사분위/1사분위 (가방·지갑처럼 다른 물건이 섞이면 커진다)
    spread = (core[len(core) * 3 // 4] / core[len(core) // 4]) if len(core) >= 4 and core[len(core) // 4] else 1
    reliable = spread <= scam.RULES["price"]["spread_limit"]
    for it in kept:
        it["_reliable"] = reliable

    # 같은 글을 여러 곳에 올린 경우(제목·가격 동일, 사이트 다름) 하나로 묶고 다른 곳 링크를 붙인다
    kept = merge_crossposts(kept)
    counts = {s: 0 for s in sites}
    for it in kept:
        counts[it["site"]] = counts.get(it["site"], 0) + 1

    # 사기 검사: 본품으로 보이는 싼 매물 상위 deep 개는 상세(판매자 이력·본문)까지 확인
    # 부분품·액세서리·여러 모델 나열 글은 빼고 완제품 위주로 검사 대상을 고른다
    # 두 구간을 나눠 검사한다: 미끼 가격 구간(사기 표시용) + 추천 가능 구간(최저가 추천용)
    whole = [i for i in kept if i["tag"] not in ("의심", "나눔")
             and not (scam.text_flags(i["title"])[3] & scam.NOT_WHOLE)]
    bait_r = scam.RULES["price"]["bait_ratio"]
    n_bait = deep // 2
    targets = [i for i in whole if i["ratio"] < bait_r][:n_bait]
    targets += [i for i in whole if i["ratio"] >= bait_r][:deep - len(targets)]
    details = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(get_detail, i["site"], i["key"]): id(i) for i in targets}
        for f in concurrent.futures.as_completed(futs):
            try:
                details[futs[f]] = f.result()
            except Exception:
                pass
    for it in kept:
        scam.assess(it, details.get(id(it)))
        it.pop("_desc", None)
        it.pop("_reliable", None)
        it.pop("_sample", None)
    risky = sum(1 for i in kept if i["risk"]["level"] == "위험")
    # 가장 싼 '안전' 매물: 판매자 검사를 마쳤고 양호, 부품·부분품이 아닌 것
    # 고장·하자를 밝힌 매물은 정상품 최저가와 비교가 안 되므로 뺀다
    best = [i for i in kept if i["tag"] not in ("의심", "나눔") and i["risk"]["checked"] and i["risk"]["level"] == "양호"
            and not any(g["cat"] == "표시" for g in i["risk"]["good"])
            and not any("하자" in g["text"] for g in i["risk"]["good"])
            # 미끼 가격 수준(시세의 55% 미만)은 다른 검사를 통과해도 추천하지 않는다
            and i["ratio"] >= scam.RULES["price"]["bait_ratio"]][:3]
    q1 = prices[len(prices) // 4] if prices else 0
    return {
        "query": q,
        "count": len(kept),
        "raw_count": len(results),
        "per_site": counts,
        "risky": risky,
        "best": [kept.index(i) for i in best],
        "price_floor": floor,
        "checked": len(details),
        "lookup_sites": scam.RULES["lookup_sites"],
        "stats": {"median": median, "spread": round(spread, 2), "reliable": reliable, "min": prices[0] if prices else 0,
                  "max": prices[-1] if prices else 0, "q1": q1},
        "items": kept,
        "errors": errors,
        "fetched_at": time.strftime("%Y-%m-%d %H:%M:%S"),
    }


# ───────────────────────── 웹 서버 ─────────────────────────
class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        if u.path in ("/", "/index.html"):
            return self._send(200, (HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
        if u.path == "/manifest.webmanifest":
            return self._send(200, (HERE / "manifest.webmanifest").read_bytes(),
                              "application/manifest+json")
        if u.path == "/api/search":
            qs = urllib.parse.parse_qs(u.query, keep_blank_values=True)   # 제외어를 비우면 정말 비운 것으로
            q = (qs.get("q", [""])[0]).strip()
            if not q:
                return self._send(400, json.dumps({"error": "검색어를 입력하세요"}), "application/json")
            sites = [s for s in qs.get("sites", ["daangn,bunjang,joongna"])[0].split(",") if s]
            exclude = qs.get("exclude", [",".join(BUYING_WORDS)])[0].split(",")
            res = analyze(q, sites, [w.strip() for w in exclude],
                          to_int(qs.get("min", [""])[0]), to_int(qs.get("max", [""])[0]),
                          qs.get("sold", ["0"])[0] == "1",
                          qs.get("strict", ["1"])[0] == "1")
            return self._send(200, json.dumps(res, ensure_ascii=False), "application/json; charset=utf-8")
        if u.path == "/api/check":
            qs = urllib.parse.parse_qs(u.query)
            site, key = qs.get("site", [""])[0], qs.get("key", [""])[0]
            if site not in DETAILS or not key:
                return self._send(400, json.dumps({"error": "site/key 필요"}), "application/json")
            item = {"site": site, "title": qs.get("title", [""])[0],
                    "ratio": float(qs.get("ratio", ["1"])[0]), "tag": qs.get("tag", [""])[0],
                    "price": to_int(qs.get("price", [""])[0]),
                    "_reliable": qs.get("reliable", ["1"])[0] == "1"}
            try:
                scam.assess(item, get_detail(site, key))
            except Exception as e:
                return self._send(502, json.dumps({"error": f"상세 조회 실패: {e}"}, ensure_ascii=False),
                                  "application/json; charset=utf-8")
            return self._send(200, json.dumps(item["risk"], ensure_ascii=False), "application/json; charset=utf-8")
        self._send(404, "not found", "text/plain")

    def log_message(self, fmt, *args):
        pass


def main():
    ap = argparse.ArgumentParser(description="중고 최저가 찾기")
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--host", default="0.0.0.0", help="휴대폰에서 접속하려면 0.0.0.0 (기본)")
    ap.add_argument("--cli", metavar="검색어", help="서버 없이 터미널에서 바로 검색")
    a = ap.parse_args()
    if a.cli:
        r = analyze(a.cli, list(SITES), BUYING_WORDS, None, None, False)
        print(f"'{a.cli}' {r['count']}건, 중간값 {r['stats']['median']:,.0f}원  {r['errors'] or ''}")
        for it in r["items"][:20]:
            rk = it["risk"]
            print(f"{it['price']:>10,}원  {it['tag']:<3} {rk['level']}{rk['score']:>3} [{it['site']}] {it['title'][:36]}  {it['url']}")
            for why in rk["reasons"] + rk["good"]:
                print(f"{'':>16}- [{why['cat']}] {why['text']} ({why['score']:+d})")
        return
    srv = ThreadingHTTPServer((a.host, a.port), Handler)
    print(f"중고 최저가 찾기 실행 중 → http://localhost:{a.port}  (종료: Ctrl+C)")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
