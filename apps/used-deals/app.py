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

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
TIMEOUT = 15
HERE = Path(__file__).resolve().parent

# 판매글이 아닌 '삽니다' 글을 거르는 기본 단어
BUYING_WORDS = ["구합니다", "구해요", "구매합니다", "삽니다", "매입", "구함", "사요"]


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
def search_bunjang(q):
    url = ("https://api.bunjang.co.kr/api/search/v8/web/search?"
           + urllib.parse.urlencode({"policyKey": "pw.product.keyword", "q": q,
                                     "sort": "score", "size": 60}))
    data = json.loads(http_get(url))
    rows = (data.get("data", {}).get("responses", {}).get("mainGrid", {})
            .get("searchResponse", {}).get("data", []))
    items = []
    for p in rows:
        if p.get("type") != "PRODUCT" or p.get("ad"):
            continue
        img = (p.get("productImage") or "").replace("{res}", "400")
        items.append({
            "site": "bunjang",
            "title": p.get("name", ""),
            "price": to_int(p.get("price")),
            "image": img,
            "url": f"https://m.bunjang.co.kr/products/{p['pid']}",
            "location": "",
            "time": p.get("updatedAt", ""),
            "status": "판매중" if p.get("status") == "SELLING" else "예약/완료",
        })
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
            "location": (a.get("region") or {}).get("name", ""),
            "time": a.get("boostedAt") or a.get("createdAt", ""),
            "status": status_map.get(a.get("status"), a.get("status", "")),
        })
    return items


# ───────────────────────── 중고나라 ─────────────────────────
def search_joongna(q):
    url = "https://web.joongna.com/search/" + urllib.parse.quote(q)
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
            "location": p.get("mainLocationName") or "",
            "time": (p.get("sortDate") or "").replace(" ", "T") + "+09:00" if p.get("sortDate") else "",
            "status": state_map.get(p.get("state"), "판매중"),
        })
    return items


SITES = {"daangn": search_daangn, "bunjang": search_bunjang, "joongna": search_joongna}


# ───────────────────────── 가격 분석 ─────────────────────────
def matches(q, title):
    """검색어의 모든 단어가 제목에 들어 있는지(띄어쓰기·대소문자 무시)."""
    t = re.sub(r"\s+", "", title).lower()
    return all(tok in t for tok in q.lower().split())


def analyze(q, sites, exclude, min_price, max_price, include_sold, strict=True):
    results, errors = [], {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        futs = {ex.submit(SITES[s], q): s for s in sites if s in SITES}
        for f in concurrent.futures.as_completed(futs):
            s = futs[f]
            try:
                results.extend(f.result())
            except Exception as e:  # 한 사이트가 실패해도 나머지는 보여준다
                errors[s] = f"{type(e).__name__}: {e}"

    words = [w for w in exclude if w]
    counts = {s: 0 for s in sites}
    kept = []
    for it in results:
        p = it["price"]
        if p is None or p <= 0:
            continue
        if any(w in it["title"] for w in words):
            continue
        if strict and not matches(q, it["title"]):
            continue
        if not include_sold and it["status"] not in ("판매중", ""):
            continue
        if min_price and p < min_price:
            continue
        if max_price and p > max_price:
            continue
        kept.append(it)
        counts[it["site"]] = counts.get(it["site"], 0) + 1

    prices = sorted(i["price"] for i in kept)
    median = statistics.median(prices) if prices else 0
    # 액세서리·박스 같은 초저가 글이 시세를 끌어내리지 않도록 한 번 더 걸러 중간값을 잡는다
    core = [p for p in prices if p >= median * 0.35]
    if core:
        median = statistics.median(core)
    for it in kept:
        ratio = it["price"] / median if median else 1
        it["ratio"] = round(ratio, 3)
        if ratio < 0.35:
            it["tag"] = "의심"      # 부품·액세서리·미끼 가격일 가능성
        elif ratio <= 0.8:
            it["tag"] = "저렴"
        else:
            it["tag"] = ""
    kept.sort(key=lambda i: i["price"])
    q1 = prices[len(prices) // 4] if prices else 0
    return {
        "query": q,
        "count": len(kept),
        "raw_count": len(results),
        "per_site": counts,
        "stats": {"median": median, "min": prices[0] if prices else 0,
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
            qs = urllib.parse.parse_qs(u.query)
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
            print(f"{it['price']:>10,}원  {it['tag']:<3} [{it['site']}] {it['title'][:40]}  {it['url']}")
        return
    srv = ThreadingHTTPServer((a.host, a.port), Handler)
    print(f"중고 최저가 찾기 실행 중 → http://localhost:{a.port}  (종료: Ctrl+C)")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
