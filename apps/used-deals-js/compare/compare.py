"""파이썬 원본과 자바스크립트 이식본에 같은 입력을 넣고 결과(점수·등급·사유 등)가 같은지 비교한다.

사용: python3 compare/compare.py /path/to/apps/used-deals
(원본 폴더를 안 주면 ../../used-deals 와 환경변수 USED_DEALS_PY 를 차례로 찾는다)
"""
import copy
import json
import os
import random
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
repo = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("USED_DEALS_PY", ROOT.parent / "used-deals")).resolve()
sys.path.insert(0, str(repo))
import app  # noqa: E402
import scam  # noqa: E402

rnd = random.Random(20261216)


def days_ago(n):
    # 경계(정확히 n일)에서 두 언어의 '지금' 시각 차이로 결과가 갈리지 않게 반나절 더한다
    return (datetime.now(timezone.utc) - timedelta(days=n, hours=12)).isoformat()


# ── 문장 재료 (원본 테스트 문장 + 까다로운 문장) ──
FRAG = []
for v in __import__("test_scam").TextRules.CASES.values():
    FRAG += v
FRAG += [
    "깨끗하게 사용했습니다. 배터리 90%, 채팅 주세요.", "다이슨 에어랩 멀티 스타일러", "에어랩 스타일러 컴플리트",
    "삼성 텔레비전 리모컨 포함", "카톡 안 받아요, 앱 채팅으로만", "선입금 절대 안 받습니다", "카톡 사절",
    "정품급 아님 ... 가품 아닙니다", "카톡 주시면 안내해 드려요", "가품일시 세배보상해 드려요", "가품시 200% 환불",
    "사설 감정에서 가품으로 판정될 경우 100% 환불", "가품·위생·불량 걱정 없는 100% 정품",
    "번개페이 안전결제(택배) 및 직거래 모두 가능합니다", "분실·도난 조회도 완료했고 선택약정 조회 완료",
    "본체 고장, 통교체 필요. 문자 주세요", "문자 010-1234-5678 / 국민 123456-01-234567 선입금",
    "미개봉 새상품", "사용감 있음", "택배거래만 해요", "배터리 89%, 생활기스 있어요", "팝니다",
    # 유니코드·줄바꿈이 섞인 까다로운 경우
    "디엠dm주세요", "dm 주세요", "DM으로 연락", "아이디:abc_12", "ID： scamer99", "０１０-１２３４-５６７８",
    "010 1234 5678\r\n카톡😀 안 해요", "카톡😀😀😀😀😀😀😀😀😀😀😀😀😀😀😀😀😀😀😀 안 해요", "아이폰 잠금\n", "아이폰 잠금",
    "아이폰잠금", "잠금 해제 완료", "s급 레플", "sa급 미러", "xs급 레플", "naver.com 링크", "abc.co.kr/x", "샘플.com",
    "다른 분이\n입금 대기", "다른 분이 입금 대기", "가품으로\n판정시 환불", "직거래 x", "안전결제 x 요", "택배 만",
    "에어팟 오른쪽", "버즈 프로\n본체", "케이스 + 충전기", "+ 케이스", "13, 14, 15", "1/2/3", "123/45/6",
    "토스 아이디 abc", "  공 일 공 ", "　카톡　", "카 톡", "Telegram @x", "TELEGRAM", "오픈 카톡",
    "인스타로 연락", "라인 ID", "a@b.store", "bit.ly/abc", "HTTPS://X.Y", "급처", "급 매", "이사 가요",
    "수량 3", "재고 많아요", "여러 대 있어요", "100 % 안전", "사기꾼 아닙니다", "도난품 아님", "분실 신고 안된",
]
TITLES = [
    "아이폰 15 프로 128", "아이폰15프로맥스", "아이폰 15 pro 128", "에어팟 프로2 오른쪽 유닛", "아이폰 15 프로 케이스",
    "아이폰 15프로맥스 틸타 풀셋", "아이패드 미니6 + 케이스", "아이패드 미니6 케이스 포함", "아이폰 15 프로 256 풀박스",
    "아이폰17e 판매합니다 +13,14,15,16,프로시리즈", "아이폰 15 프로 128/256", "샤넬 클래식 카드홀더",
    "아이패드 미니 5 256GB", "아이패드미니6 64g", "아이패드 미니6세대", "에어팟프로1세대 A2190", "에어팟 프로2 c타입",
    "다이슨에어랩 컴플리트", "21.1.15) 12프로 아이폰 공기계", "아이폰 15 프로 ios 17.15", "아이폰 15 프로맥스 256",
    "iPhone 15 Pro Max", "갤럭시 S24 울트라", "갤럭시 s24+ 256", "갤럭시 S24 FE", "갤럭시 S24 256GB 자급제",
    "에어팟 프로 2세대 라이트닝", "아이폰 15 프로 애플케어플러스", "아이폰 15 프로 애플케어+ 남음", "아이패드 미니6 64기가",
    "아이폰 15프로 라이트블루 케이스", "갤럭시 탭 s9 lite", "갤럭시 s24 엣지", "맥북 에어 m2 미니멀", "iPhone15 PRO",
    "아이폰 15 프로 ０１５", "아이폰 15 프로 [구합니다]", "아이폰 15 프로 나눔", "아이폰 박스 나눔", "갤럭시 S24 PLUS",
    "갤럭시s24 플러스", "갤럭시 s24 케어플러스", "아이폰 15 프로 🍎 급처", "아이폰\t15　프로",
]
QUERIES = ["아이폰 15 프로", "아이패드 미니 6", "에어팟 프로 2", "갤럭시 s24", "다이슨 에어랩", "아이폰 15 프로 맥스",
           "갤럭시 s24 울트라", "맥북 에어 m2", "iphone 15 pro", "갤럭시 탭 s9", "아이폰 15"]
SITES = ["bunjang", "joongna", "daangn"]


def rand_text():
    parts = rnd.sample(FRAG, rnd.randint(1, 4))
    return rnd.choice([" ", "\n", ", ", "", ". "]).join(parts)


def rand_seller(site):
    s = {}
    if rnd.random() < 0.15:
        return rnd.choice([None, {}])
    if site == "bunjang" or rnd.random() < 0.2:
        s["join_date"] = rnd.choice([days_ago(rnd.choice([1, 3, 29, 31, 60, 89, 95, 900])), None, "bad-date",
                                     "2025-01-01", "2025-01-01T10:00:00", "2025-01-01 10:00:00+09:00"])
        s["sales"] = rnd.choice([0, 0, 3, 60, None])
        s["products"] = rnd.choice([0, 5, 10, 25, None])
        s["official"] = rnd.random() < 0.1
    if site == "joongna" or rnd.random() < 0.2:
        s["safe_pay"] = rnd.choice([True, False, None])
    if site == "daangn" or rnd.random() < 0.2:
        s["manner"] = rnd.choice([32.1, 33.9, 34.5, 36.5, 36.4, 38.2, 40.5, 41.3, 50.5, None])
        s["articles"] = rnd.choice([0, 1, 2, 7])
    s["reviews"] = rnd.choice([0, 0, 2, 3, 5, 20, 50, None])
    s["rating"] = rnd.choice([0, 3.0, 3.25, 3.45, 3.5, 4.25, 4.35, 4.5, 4.9, 4.95, None])
    s["meet"] = rnd.choice([True, False, None])
    return s


def rand_item():
    site = rnd.choice(SITES)
    it = {"site": site, "title": rnd.choice(TITLES + [rand_text()]), "_desc": rand_text() if rnd.random() < 0.8 else "",
          "ratio": rnd.choice([None, 0.05, 0.3, 0.36, 0.4, 0.5, 0.545, 0.55, 0.6, 0.6875, 0.7, 0.95, 1.0, 1.3]),
          "tag": rnd.choice(["", "", "저렴", "의심", "나눔"]), "price": rnd.choice([None, 0, 5000, 300000, 700000, 1200000])}
    if rnd.random() < 0.3:
        it["_reliable"] = rnd.choice([True, False, None])
    detail = None
    r = rnd.random()
    if r < 0.6:
        detail = {"description": rand_text() if rnd.random() < 0.9 else rnd.choice(["", "팝니다", "   "]),
                  "seller": rand_seller(site)}
    elif r < 0.65:
        detail = {}
    return it, detail


def py_sets(x):
    return sorted(x)


def listing(site, i, title, price, sample=False, status="판매중"):
    it = {"site": site, "title": title, "price": price, "image": "", "url": f"https://x/{site}/{i}", "key": str(i),
          "location": "", "time": "", "status": status}
    if sample:
        it["_sample"] = True
    if site == "daangn":
        it["_desc"] = rand_text()
    return it


def analyze_fixture(n, q):
    pool_titles = [t for t in TITLES if rnd.random() < 0.6] + [q, q + " 256", q + " 풀박스", q + " 급처", q.replace(" ", "")]
    fx = {"q": q, "sites": {}, "cheap": {}, "details": {}}
    base = rnd.choice([450000, 800000, 1200000])
    key = 0

    def mk(site, count, sample, lo, hi):
        nonlocal key
        out = []
        for _ in range(count):
            key += 1
            # 겹치는 매물(같은 key)과 여러 사이트 같은 글(제목·가격 동일)을 일부러 섞는다
            k = key if rnd.random() > 0.15 or key < 3 else rnd.randint(1, key - 1)
            price = rnd.choice([rnd.randint(lo, hi) // 1000 * 1000, 0, 500, 1000, None, base]) if rnd.random() < 0.2 \
                else rnd.randint(lo, hi) // 1000 * 1000
            title = rnd.choice(pool_titles) + ("" if rnd.random() < 0.7 else rnd.choice([" 나눔", " 미개봉", " 구합니다"]))
            if rnd.random() < 0.25:  # 여러 사이트에 같은 글(제목·가격 동일)도 일부러 만든다
                title, price = rnd.choice([q, q.replace(" ", "") + "!"]), base
            st = rnd.choice(["판매중"] * 6 + ["예약중", "판매완료", "", "예약/완료"])
            out.append(listing(site, k, title, price, sample, st))
            if rnd.random() < 0.8:
                fx["details"][f"{site}|{k}"] = {"description": rand_text(), "seller": rand_seller(site)}
        return out

    for s in SITES:
        if rnd.random() < 0.1 and n % 3 == 0:
            fx["sites"][s] = "RuntimeError: blocked"
        else:
            fx["sites"][s] = mk(s, rnd.randint(0, 25), s != "daangn" or True, int(base * 0.05), int(base * 1.6))
    for s in ["bunjang", "joongna"]:
        if rnd.random() < 0.1:
            fx["cheap"][s] = "TimeoutError: slow"
        else:
            fx["cheap"][s] = mk(s, rnd.randint(0, 25), False, int(base * 0.3), int(base * 1.0))
    sites = rnd.sample(SITES, rnd.randint(1, 3))
    fx["opts"] = {
        "sites": sites,
        "exclude": rnd.choice([app.BUYING_WORDS, [], ["케이스", ""]]),
        "minPrice": rnd.choice([None, None, 100000]),
        "maxPrice": rnd.choice([None, None, int(base * 1.2)]),
        "includeSold": rnd.random() < 0.3,
        "strict": rnd.random() < 0.8,
        "deep": rnd.choice([36, 6, 2]),
    }
    return fx


def run_py_analyze(fx):
    order = {s: i for i, s in enumerate(fx["opts"]["sites"])}

    def fake(site, v, wait):
        def f(q, *a):
            # 파이썬은 먼저 끝난 사이트 순서로 결과를 붙이므로, 사이트 목록 순서대로 끝나게 맞춘다
            time.sleep(wait)
            if isinstance(v, str):
                name, msg = v.split(": ")
                raise type(name, (Exception,), {})(msg)
            return copy.deepcopy(v)
        return f

    app.SITES = {s: fake(s, v, 0.05 * order.get(s, 0)) for s, v in fx["sites"].items()}
    cheap_order = [s for s in fx["opts"]["sites"] if s in fx["cheap"]]
    app.CHEAP = {s: fake(s, v, 0.05 * (cheap_order.index(s) if s in cheap_order else 0)) for s, v in fx["cheap"].items()}

    def get_detail(site, key):
        d = fx["details"].get(f"{site}|{key}")
        if d is None:
            raise RuntimeError("no detail")
        return copy.deepcopy(d)

    app.get_detail = get_detail
    o = fx["opts"]
    r = app.analyze(fx["q"], o["sites"], o["exclude"], o["minPrice"], o["maxPrice"], o["includeSold"], o["strict"], o["deep"])
    r.pop("fetched_at")
    return r


# ── 사이트 파싱용 가짜 응답 ──
def bunjang_resp(n, cursor):
    data = []
    for i in range(n):
        data.append({"type": rnd.choice(["PRODUCT"] * 5 + ["AD_BANNER"]), "ad": rnd.random() < 0.1,
                     "pid": 1000 + i, "name": rnd.choice(TITLES), "price": rnd.choice(["1,200,000", 450000, "450000.0", None, "abc"]),
                     "productImage": "https://img/{res}/a.jpg", "updatedAt": "2026-12-01T10:00:00",
                     "status": rnd.choice(["SELLING", "RESERVED"])})
        if rnd.random() < 0.1:
            data[-1].pop("name")
    return json.dumps({"data": {"responses": {"mainGrid": {"searchResponse": {"data": data, "nextCursor": cursor}}}}},
                      ensure_ascii=rnd.random() < 0.5)


def daangn_html(n):
    arr = []
    for i in range(n):
        arr.append({"title": rnd.choice(TITLES) + ' "따옴표" ] } [', "price": rnd.choice(["300000.0", "1,000", None]),
                    "thumbnail": rnd.choice(["https://t/1.jpg", None]), "href": f"/kr/buy-sell/a-{i}/",
                    "content": rand_text() + "\\ 끝", "region": rnd.choice([{"name": "역삼동"}, None, {}]),
                    "boostedAt": rnd.choice([None, "2026-12-01T00:00:00Z"]), "createdAt": "2026-11-01T00:00:00Z",
                    "status": rnd.choice(["Ongoing", "Reserved", "Closed", "Weird"])})
    return '<html><script>window.__x={"foo":[1,2],"buySellArticles":' + json.dumps(arr, ensure_ascii=False) + ',"bar":"]"}</script></html>'


def rsc_html(payload):
    cut = sorted(rnd.sample(range(1, len(payload)), 3))
    parts = [payload[a:b] for a, b in zip([0] + cut, cut + [len(payload)])]
    return "<html>" + "".join(f'<script>self.__next_f.push([1,{json.dumps(p, ensure_ascii=rnd.random() < 0.5)}])</script>' for p in parts) + "</html>"


def joongna_html(n, style):
    items = []
    for i in range(n):
        items.append({"seq": 500 + i, "title": rnd.choice(TITLES), "price": rnd.choice([350000, "1,000", None]),
                      "url": "https://img?size=150", "mainLocationName": rnd.choice(["서울", None]),
                      "sortDate": rnd.choice(["2026-12-01 10:00:00", None]), "state": rnd.choice([0, 1, 2, 3, 9])})
    items.append({"notseq": 1})
    body = json.dumps(items, ensure_ascii=False)
    if style == 0:
        payload = '0:["$","x",{"totalSize":%d,"searchStartDT":"2026-12-01","items":%s}]' % (n, body)
    elif style == 1:
        payload = '1:{"data":{"items":' + body + '}}'
    else:
        payload = '2:{"nothing":true}'
    return rsc_html(payload)


def make_parse_cases():
    cases = []

    def record(fn_py, js_fn, args_py, args_js, router):
        asked = []

        def http_get(url, headers=None):
            asked.append(url)
            return router(url)

        app.http_get = http_get
        try:
            res = fn_py(*args_py)
            if isinstance(res, tuple):
                res = list(res)
        except Exception as e:  # noqa: BLE001
            res = {"error": f"{type(e).__name__}"}
        responses = {u: router(u) for u in asked}
        cases.append({"fn": js_fn, "args": args_js, "responses": responses, "py": {"result": res, "urls": asked}})

    for q in ["아이폰 15 프로", "a/b *~ (1)", "갤럭시 s24+"]:
        pages = {}

        def bj(url):
            if url not in pages:
                pages[url] = bunjang_resp(rnd.randint(0, 6), rnd.choice(["c1", "c2", None]) if len(pages) < 5 else None)
            return pages[url]
        record(app.search_bunjang, "searchBunjang", [q], [q], bj)
        record(app.cheap_bunjang, "cheapBunjang", [q, 123456], [q, 123456], bj)
        record(app.cheap_bunjang, "cheapBunjang", [q, 0], [q, 0], bj)
        dg = {}
        record(app.search_daangn, "searchDaangn", [q], [q], lambda u: dg.setdefault(u, daangn_html(rnd.randint(0, 5))))
        record(app.search_daangn, "searchDaangn", [q + "x"], [q + "x"], lambda u: "<html>no data</html>")
        jn = {}
        record(app.search_joongna, "searchJoongna", [q], [q], lambda u: jn.setdefault(u, joongna_html(rnd.randint(0, 5), rnd.randint(0, 2))))
        record(app.cheap_joongna, "cheapJoongna", [q, 99999], [q, 99999],
               lambda u: jn.setdefault(u, joongna_html(rnd.randint(0, 5), rnd.randint(0, 1))))

    # 상세 페이지
    for i in range(6):
        shop = rnd.choice([{"name": "가게", "joinDate": "2024-01-01T00:00:00", "reviewCount": 3, "reviewRating": 4.5,
                            "salesCount": 9, "isOfficialSeller": rnd.random() < 0.3}, None, {}])
        prod = rnd.choice([{"description": rand_text(), "trade": {"inPerson": rnd.choice([True, False])}}, {}, {"description": None}])
        body = json.dumps({"data": {"shop": shop, "product": prod, "shopProductCount": rnd.choice([3, None])}}, ensure_ascii=False)
        record(app.detail_bunjang, "detailBunjang", [77 + i], [77 + i], lambda u, b=body: b)
    for i in range(6):
        obj = {"productSeq": 900 + i if i % 2 else str(900 + i), "productDescription": rand_text() + ' {괄호} "q"',
               "nickName": "닉", "isSafePayment": rnd.choice([True, False]), "tradeType": rnd.choice([{"isMeet": True}, None])}
        rating = rnd.choice(['"aggregateRating":{"@type":"x","ratingValue":4.7,"reviewCount":12}', ""])
        payload = 'a:{"x":1}\nb:{"product":' + json.dumps(obj, ensure_ascii=False) + "}" + rating if i != 5 else "nothing"
        html = rsc_html(payload)
        record(app.detail_joongna, "detailJoongna", [900 + i], [900 + i], lambda u, h=html: h)
    for i in range(5):
        seller = {"id": 1, "nickname": "당근이", "score": rnd.choice([36.5, 40.1]), "articles": [{"a": "}"}] * rnd.randint(0, 3)}
        html = '<html>{"x":{"seller":' + json.dumps(seller, ensure_ascii=False) + '},"content":' + json.dumps(rand_text(), ensure_ascii=False) + "}</html>"
        if i == 4:
            html = "<html>없음</html>"
        record(app.detail_daangn, "detailDaangn", [f"/kr/buy-sell/a-{i}/"], [f"/kr/buy-sell/a-{i}/"], lambda u, h=html: h)
    return cases


def first_diff(a, b, path="$"):
    """두 값에서 처음으로 달라지는 위치를 찾아 보여준다."""
    if isinstance(a, dict) and isinstance(b, dict):
        for k in list(a) + [k for k in b if k not in a]:
            if k not in a or k not in b:
                return f"{path}.{k}: 파이썬={a.get(k, '(없음)')!r} JS={b.get(k, '(없음)')!r}"
            d = first_diff(a[k], b[k], f"{path}.{k}")
            if d:
                return d
        return None
    if isinstance(a, list) and isinstance(b, list):
        for i, (x, y) in enumerate(zip(a, b)):
            d = first_diff(x, y, f"{path}[{i}]")
            if d:
                return d
        return None if len(a) == len(b) else f"{path}: 길이 {len(a)} vs {len(b)}"
    return None if a == b else f"{path}: 파이썬={a!r} JS={b!r}"


def main():
    C = {"text": [], "price": [], "seller": [], "assess": [], "matches": [], "price_ok": [], "to_int": [], "merge": [],
         "analyze": [], "parse": []}
    for _ in range(3000):
        t = rand_text()
        C["text"].append([t, rnd.choice(SITES + [None]), rnd.choice([None, rnd.choice(TITLES)])])
    for f in FRAG:
        C["text"].append([f, None, None])
    for ratio in [None, 0.0, 0.2, 0.415, 0.5, 0.545, 0.549, 0.55, 0.6, 0.6875, 0.695, 0.7, 0.705, 0.9, 1.0, 1.4]:
        for tag in ["", "의심", "나눔", "저렴"]:
            for rel in [True, False]:
                for part in [True, False]:
                    C["price"].append([ratio, tag, rel, part])
    for _ in range(1500):
        site = rnd.choice(SITES + ["other"])
        C["seller"].append([site, rand_seller(site), rnd.choice([None, 0, 299999, 300000, 900000]),
                            rnd.choice([None, "", "팝니다", "   짧은 글   ", "😀" * 14, "😀" * 15, "충분히 긴 설명 글입니다 정말로요 진짜"])])
    for _ in range(4000):
        C["assess"].append(list(rand_item()))
    for q in QUERIES:
        for t in TITLES:
            C["matches"].append([q, t, ""])
    # 본문까지 보는 일치 (제목에 없고 본문에만 있는 단어)
    descs = ["", "논슬립 옷걸이 20개 일괄", "프로 맥스 아님", "15 프로 256", "미니 6세대", "케이스 포함", "아이폰"]
    for _ in range(600):
        C["matches"].append([rnd.choice(QUERIES + ["논슬립 옷걸이"]), rnd.choice(TITLES + ["옷걸이 팝니다", "논슬립 20개"]), rnd.choice(descs)])
    for _ in range(500):
        C["price_ok"].append({"title": rnd.choice(TITLES + ["나눔", "나눔 안해요", "나눔X", "무료나눔", "나눔 불가", "나 눔"]),
                              "price": rnd.choice([None, -1, 0, 1, 999, 1000, 1001, 50000]),
                              **({"_desc": rnd.choice(["", None, "나눔합니다", "나눔 아님"])} if rnd.random() < 0.5 else {})})
    C["to_int"] = ["1,200", "1_000", " 12 ", "12.9", "-3.7", "1e3", "abc", None, True, False, "", "nan", 0, 12.0, -0.5,
                   "0x10", "1__0", "_1", "1.", ".5", "+7", "  -  ", 450000, "450000.0", "١٢", "1,2,3"]
    C["to_int"] = [v for v in C["to_int"] if v != "١٢"]  # 아랍 숫자는 파이썬만 읽는다 (README 참고)
    for _ in range(300):
        items = []
        for i in range(rnd.randint(0, 8)):
            items.append({"site": rnd.choice(SITES), "title": rnd.choice(["아이폰15프로", "아이폰 15프로!", "iPhone15PRO", "아이폰-15 프로"]),
                          "price": rnd.choice([420000, 430000, None]), "url": f"u{i}",
                          **({"_sample": rnd.choice([True, False, None])} if rnd.random() < 0.5 else {})})
        C["merge"].append(items)
    for n in range(60):
        C["analyze"].append(analyze_fixture(n, rnd.choice(QUERIES)))

    # ── 파이썬 계산 ──
    P = {}
    P["text"] = [[s, r, l, py_sets(h)] for s, r, l, h in (scam.text_flags(*a) for a in C["text"])]
    P["price"] = [[s, r, py_sets(h)] for s, r, h in (scam.price_flags(*a) for a in C["price"])]
    P["seller"] = [[s, r, py_sets(h)] for s, r, h in (scam.seller_flags(*a) for a in C["seller"])]
    P["assess"] = [scam.assess(copy.deepcopy(it), copy.deepcopy(d))["risk"] for it, d in C["assess"]]
    P["matches"] = [app.matches(q, t, d) for q, t, d in C["matches"]]
    P["price_ok"] = [app.price_ok(it) for it in C["price_ok"]]
    P["to_int"] = [app.to_int(v) for v in C["to_int"]]
    P["merge"] = []
    for items in C["merge"]:
        xs = copy.deepcopy(items)
        P["merge"].append([app.merge_crossposts(xs), xs])
    P["analyze"] = [run_py_analyze(fx) for fx in C["analyze"]]
    C["parse"] = make_parse_cases()
    P["parse"] = [c.pop("py") for c in C["parse"]]

    with tempfile.TemporaryDirectory() as td:
        ip, op = Path(td) / "in.json", Path(td) / "out.json"
        ip.write_text(json.dumps(C, ensure_ascii=False), "utf-8")
        subprocess.run(["node", str(HERE / "run_js.mjs"), str(ip), str(op)], check=True)
        J = json.loads(op.read_text("utf-8"))
    P = json.loads(json.dumps(P, ensure_ascii=False))  # 튜플·float 표기를 JSON 기준으로 맞춘다
    # 중고나라 낮은가격순은 여러 페이지를 동시에 요청하므로 요청 순서는 비교하지 않는다(주소 목록만 비교)
    for side in (P, J):
        for c in side["parse"]:
            c["urls"] = sorted(c["urls"])

    total_bad = 0
    for k in P:
        bad = [i for i, (a, b) in enumerate(zip(P[k], J[k])) if a != b]
        if len(P[k]) != len(J[k]):
            bad.append("length")
        total_bad += len(bad)
        print(f"{k:9s} {len(P[k]):5d}건  {'일치' if not bad else f'다름 {len(bad)}건'}")
        for i in bad[:3]:
            if i == "length":
                continue
            src = C[k][i] if k != "parse" else {kk: C[k][i][kk] for kk in ("fn", "args")}
            print("   입력:", json.dumps(src, ensure_ascii=False)[:400])
            print("   파이썬:", json.dumps(P[k][i], ensure_ascii=False)[:600])
            print("   JS    :", json.dumps(J[k][i], ensure_ascii=False)[:600])
            print("   처음 다른 곳:", first_diff(P[k][i], J[k][i]))
    n = sum(len(v) for v in P.values())
    print(f"\n총 {n}건 비교, 다른 결과 {total_bad}건")
    sys.exit(1 if total_bad else 0)


if __name__ == "__main__":
    main()
