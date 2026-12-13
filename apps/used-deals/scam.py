"""사기 의심 매물 판별. 규칙은 scam_rules.json 에 있다.

점수 = 본문 문구(카테고리별) + 가격(시세 대비) + 판매자 이력 + 조합 규칙.
판매자 이력은 상세 페이지를 가져온 매물(checked=True)에만 반영된다.
각 이유는 {"cat": 카테고리, "text": 설명, "score": 점수} 형태로 돌려준다.
"""
import json
import re
from datetime import datetime, timezone
from pathlib import Path

RULES = json.loads((Path(__file__).resolve().parent / "scam_rules.json").read_text("utf-8"))
_TEXT = [(r, [re.compile(p, re.I) for p in r["patterns"]]) for r in RULES["text_rules"]]
_NEG = re.compile(RULES["negation_pattern"], re.I)
_PHONE = re.compile(r"0\s*1\s*[016789][\s\-.]*\d{3,4}[\s\-.]*\d{4}")
_ACCOUNT = re.compile(r"(?<!\d)\d{2,6}-\d{2,6}-\d{2,8}(?!\d)")
_LEVEL_RANK = {"양호": 0, "주의": 1, "위험": 2}
NOT_WHOLE = set(RULES["not_whole"])  # 완제품이 아닌 표시 (부분품·액세서리·여러 모델 나열)
_LABEL = {r["id"]: r["label"] for r in RULES["text_rules"]}


def _reason(cat, text, score):
    return {"cat": cat, "text": text, "score": score}


def _find(pats, text, negatable):
    """패턴이 걸린 첫 위치를 찾는다. 부정어가 바로 뒤에 붙은 경우('카톡 안 해요')는 건너뛴다."""
    for p in pats:
        for m in p.finditer(text):
            if negatable and _NEG.match(text[m.end():m.end() + 20]):
                continue
            return m
    return None


def text_flags(text, site=None, title=None):
    """본문/제목 검사. 반환: (점수, 이유 목록, 조회할 번호, 걸린 규칙 id 집합)
    scope='title' 규칙은 title 에만 적용한다 (title 이 없으면 text 전체를 제목으로 본다)."""
    text = text or ""
    score, reasons, hits = 0, [], set()
    for rule, pats in _TEXT:
        target = (title if title is not None else text) if rule.get("scope") == "title" else text
        m = _find(pats, target, rule.get("negatable", False))
        if not m:
            continue
        hits.add(rule["id"])
        sc = rule.get("site_scores", {}).get(site, rule["score"])
        if sc == 0:
            continue
        score += sc
        reasons.append(_reason(rule["category"], f"{rule['label']} ('{m.group(0).strip()[:20]}')", sc))
    lookups = []
    for m in _PHONE.finditer(text):
        lookups.append({"type": "전화번호", "value": re.sub(r"\D", "", m.group(0))})
    for m in _ACCOUNT.finditer(text):
        lookups.append({"type": "계좌번호", "value": m.group(0)})
    return score, reasons, lookups, hits


def price_flags(ratio, tag, reliable=True, part=False):
    """시세 대비 가격 검사.
    - 부품·액세서리 초저가(tag='의심'), 나눔 글, 부분품(part)은 가격 비교를 하지 않는다.
    - 시세 편차가 크면(reliable=False) 점수를 줄이고 '미끼 가격'으로 단정하지 않는다."""
    pr = RULES["price"]
    if tag in ("의심", "나눔") or ratio is None or part:
        return 0, [], set()
    pct = round((ratio - 1) * 100)
    note = "" if reliable else " · 시세 편차가 커서 참고만"
    f = 1 if reliable else pr["unreliable_factor"]
    if ratio < pr["bait_ratio"]:
        sc = round(pr["bait_score"] * f)
        return sc, [_reason("가격", f"{pr['bait_label']} (시세 {pct}%{note})", sc)], \
            {"bait_price"} if reliable else {"low_price"}
    if ratio < pr["low_ratio"]:
        sc = round(pr["low_score"] * f)
        return sc, [_reason("가격", f"{pr['low_label']} (시세 {pct}%{note})", sc)], {"low_price"}
    return 0, [], set()


def _days_since(iso):
    try:
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return (datetime.now(timezone.utc) - dt).days
    except (AttributeError, ValueError):
        return None


def seller_flags(site, s, price=None, desc=None):
    """판매자 정보 검사. 좋은 이력은 음수 점수. 반환: (점수, 이유 목록, 걸린 id 집합)"""
    r = RULES["seller"]
    if not s:
        return 0, [], set()
    out, hits = [], set()

    def add(hid, text, sc):
        hits.add(hid)
        out.append(_reason("판매자" if sc > 0 else "안심", text, sc))

    reviews = s.get("reviews") or 0
    rating = s.get("rating") or 0

    if site == "bunjang":
        if s.get("official"):
            add("official", "번개장터 공식 인증 판매자", r["official_bonus"])
        days = _days_since(s.get("join_date"))
        if days is not None:
            if days < r["new_account_days"]:
                add("new_account", f"가입 {days}일 된 새 계정", r["new_account_score"])
            elif days < r["young_account_days"]:
                add("young_account", f"가입 {days}일 (3개월 미만)", r["young_account_score"])
        if not reviews and not s.get("sales"):
            add("no_history", "거래 후기·판매 이력 없음", r["no_history_score"])
            if (s.get("products") or 0) >= r["many_products_no_review"]:
                add("many_products", f"후기 없이 매물만 {s['products']}개 올린 계정",
                    r["many_products_no_review_score"])

    if site == "joongna":
        if not reviews:
            add("no_history", "판매자 후기 없음", r["joongna_no_review_score"])
        if s.get("safe_pay") is False:
            add("no_safepay", "안전결제 미지원", r["no_safepay_score"])

    if site == "daangn":
        m = s.get("manner")
        if m is not None:
            if m < r["manner_bad"]:
                add("manner_bad", f"매너온도 매우 낮음 ({m}°C)", r["manner_bad_score"])
            elif m < r["manner_low"]:
                add("manner_low", f"매너온도 낮음 ({m}°C)", r["manner_low_score"])
            elif m >= r["manner_good"]:
                add("manner_good", f"매너온도 {m}°C", r["manner_good_bonus"])
            elif m == r["manner_default"] and (s.get("articles") or 0) <= 1:
                add("new_account", "기본 매너온도(36.5°C) 그대로인 새 계정 추정", r["default_manner_new_score"])
        if s.get("articles") == 1:
            add("single_article", "판매글이 이것 하나뿐", r["single_article_score"])

    if s.get("meet") is False:
        add("no_meet", "직거래 옵션 꺼짐 (택배만)", r["no_meet_score"])
    if reviews >= r["bad_rating_min_reviews"] and rating and rating < r["bad_rating"]:
        add("bad_rating", f"평점 낮음 ({rating:.1f})", r["bad_rating_score"])
    if reviews >= r["trusted_reviews"] and rating >= r["trusted_rating"]:
        add("trusted", f"후기 {reviews}개 · 평점 {rating:.1f}", r["trusted_bonus"])
    if price and price >= r["short_desc_price"] and desc is not None and len(desc.strip()) < r["short_desc_len"]:
        add("short_desc", "고가 제품인데 설명이 거의 없음", r["short_desc_score"])
    return sum(x["score"] for x in out), out, hits


def combo_flags(hits):
    """전형적인 수법 조합. 반환: (추가 점수, 최소 등급, 이유 목록)"""
    bonus, level, out = 0, "양호", []
    for c in RULES["combos"]:
        if not set(c.get("all", [])) <= hits:
            continue
        if c.get("any") and not (set(c["any"]) & hits):
            continue
        if set(c.get("unless", [])) & hits:
            continue
        b = c.get("bonus", 0)
        bonus += b
        if _LEVEL_RANK.get(c.get("level"), 0) > _LEVEL_RANK[level]:
            level = c["level"]
        out.append(_reason("조합", c["label"] if b else f"{c['label']} → {c.get('level')}", b))
    return bonus, level, out


def assess(item, detail=None):
    """item 에 risk 필드를 붙인다."""
    desc = item.get("_desc") or ""
    seller = None
    if detail:
        desc = detail.get("description") or ""
        seller = detail.get("seller")
    site = item["site"]
    ts, treasons, lookups, thits = text_flags(item["title"] + "\n" + desc, site, item["title"])
    ps, preasons, phits = price_flags(item.get("ratio"), item.get("tag"),
                                      item.get("_reliable", True), bool(thits & NOT_WHOLE))
    ss, sreasons, shits = seller_flags(site, seller, item.get("price"), desc if detail else None)
    allhits = thits | phits | shits
    cb, min_level, creasons = combo_flags(allhits)
    total = max(0, ts + ps + ss + cb)

    lv = RULES["levels"]
    level = "위험" if total >= lv["danger"] else "주의" if total >= lv["caution"] else "양호"
    if _LEVEL_RANK[min_level] > _LEVEL_RANK[level]:
        level = min_level
        total = max(total, lv["danger"] if level == "위험" else lv["caution"])

    allr = treasons + preasons + sreasons
    if item.get("tag") != "의심":
        for hid in sorted(thits & NOT_WHOLE):
            allr.append(_reason("표시", _LABEL[hid], 0))
    item["risk"] = {
        "score": total,
        "level": level,
        "reasons": creasons + [x for x in allr if x["score"] > 0],
        "good": [x for x in allr if x["score"] < 0 or (x["score"] == 0 and x["cat"] == "표시")],
        "lookups": lookups,
        "checked": detail is not None,
        "seller": seller,
    }
    return item
