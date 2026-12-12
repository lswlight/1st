"""사기 의심 매물 판별. 규칙은 scam_rules.json 에 있다.

점수 = 본문 위험 문구 + 가격(시세 대비) + 판매자 이력.
판매자 이력은 상세 페이지를 가져온 매물(checked=True)에만 반영된다.
"""
import json
import re
from datetime import datetime, timezone
from pathlib import Path

RULES = json.loads((Path(__file__).resolve().parent / "scam_rules.json").read_text("utf-8"))
_TEXT = [(r, [re.compile(p, re.I) for p in r["patterns"]]) for r in RULES["text_rules"]]
_PHONE = re.compile(r"0\s*1\s*[016789][\s\-.]*\d{3,4}[\s\-.]*\d{4}")
_ACCOUNT = re.compile(r"(?<!\d)\d{2,6}-\d{2,6}-\d{2,8}(?!\d)")


def text_flags(text):
    """본문/제목에서 위험 문구를 찾는다. (점수, 위험 이유, 조회할 번호, 안심 이유)"""
    text = text or ""
    score, reasons, good = 0, [], []
    for rule, pats in _TEXT:
        for p in pats:
            m = p.search(text)
            if m:
                score += rule["score"]
                (good if rule["score"] < 0 else reasons).append(
                    f"{rule['label']} ('{m.group(0).strip()[:20]}')")
                break
    lookups = []
    for m in _PHONE.finditer(text):
        lookups.append({"type": "전화번호", "value": re.sub(r"\D", "", m.group(0))})
    for m in _ACCOUNT.finditer(text):
        v = m.group(0)
        if not _PHONE.fullmatch(v):
            lookups.append({"type": "계좌번호", "value": v})
    return score, reasons, lookups, good


def price_flags(ratio, tag):
    """부품·액세서리로 분류된 초저가(tag='의심')는 가격 점수를 매기지 않는다."""
    pr = RULES["price"]
    if tag == "의심" or ratio is None:
        return 0, []
    if ratio < pr["bait_ratio"]:
        return pr["bait_score"], [f"{pr['bait_label']} (시세 {round((ratio - 1) * 100)}%)"]
    if ratio < pr["low_ratio"]:
        return pr["low_score"], [pr["low_label"]]
    return 0, []


def _days_since(iso):
    try:
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return (datetime.now(timezone.utc) - dt).days
    except (AttributeError, ValueError):
        return None


def seller_flags(site, s):
    """판매자 정보로 점수를 매긴다. 좋은 이력은 점수를 깎는다(음수)."""
    r = RULES["seller"]
    if not s:
        return 0, [], []
    score, bad, good = 0, [], []
    reviews = s.get("reviews")
    rating = s.get("rating") or 0

    if site == "bunjang":
        if s.get("official"):
            score += r["official_bonus"]
            good.append("번개장터 공식 인증 판매자")
        days = _days_since(s.get("join_date"))
        if days is not None:
            if days < r["new_account_days"]:
                score += r["new_account_score"]
                bad.append(f"가입 {days}일 된 새 계정")
            elif days < r["young_account_days"]:
                score += r["young_account_score"]
                bad.append(f"가입 {days}일 (3개월 미만)")
        if not reviews and not s.get("sales"):
            score += r["no_history_score"]
            bad.append("거래 후기·판매 이력 없음")

    if site == "joongna":
        if not reviews:
            score += r["joongna_no_review_score"]
            bad.append("판매자 후기 없음")
        if s.get("safe_pay") is False:
            score += r["no_safepay_score"]
            bad.append("안전결제 미지원")

    if site == "daangn":
        m = s.get("manner")
        if m is not None:
            if m < r["manner_bad"]:
                score += r["manner_bad_score"]
                bad.append(f"매너온도 매우 낮음 ({m}°C)")
            elif m < r["manner_low"]:
                score += r["manner_low_score"]
                bad.append(f"매너온도 낮음 ({m}°C)")
            elif m >= r["manner_good"]:
                score += r["manner_good_bonus"]
                good.append(f"매너온도 {m}°C")
        if s.get("articles") == 1:
            score += r["single_article_score"]
            bad.append("판매글이 이것 하나뿐")

    if reviews and reviews >= r["bad_rating_min_reviews"] and rating and rating < r["bad_rating"]:
        score += r["bad_rating_score"]
        bad.append(f"평점 낮음 ({rating:.1f})")
    if reviews and reviews >= r["trusted_reviews"] and rating >= r["trusted_rating"]:
        score += r["trusted_bonus"]
        good.append(f"후기 {reviews}개 · 평점 {rating:.1f}")
    return score, bad, good


def assess(item, detail=None):
    """item 에 risk 필드를 붙인다."""
    text = item["title"] + "\n" + (item.get("_desc") or "")
    seller = None
    if detail:
        text = item["title"] + "\n" + (detail.get("description") or "")
        seller = detail.get("seller")
    ts, treasons, lookups, tgood = text_flags(text)
    ps, preasons = price_flags(item.get("ratio"), item.get("tag"))
    ss, sbad, sgood = seller_flags(item["site"], seller)
    total = max(0, ts + ps + ss)
    # 미끼 가격 + 앱 밖 유도가 겹치면 전형적인 사기 패턴이므로 위험으로 올린다
    if ps >= RULES["price"]["bait_score"] and ts >= 20:
        total = max(total, RULES["levels"]["danger"])
    lv = RULES["levels"]
    level = "위험" if total >= lv["danger"] else "주의" if total >= lv["caution"] else "양호"
    item["risk"] = {
        "score": total,
        "level": level,
        "reasons": treasons + preasons + sbad,
        "good": tgood + sgood,
        "lookups": lookups,
        "checked": detail is not None,
        "seller": seller,
    }
    return item
