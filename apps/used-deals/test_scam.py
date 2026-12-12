"""사기 판별 규칙 테스트: python3 -m unittest test_scam -v"""
import unittest
from datetime import datetime, timedelta, timezone

import scam


def item(title="아이폰 15 프로 128", desc="", site="bunjang", ratio=1.0, tag="", price=700000):
    return {"site": site, "title": title, "_desc": desc, "ratio": ratio, "tag": tag, "price": price}


def days_ago(n):
    return (datetime.now(timezone.utc) - timedelta(days=n)).isoformat()


GOOD_SELLER = {"join_date": days_ago(900), "reviews": 50, "rating": 4.9, "sales": 60, "meet": True}


def hits(text, site=None):
    return scam.text_flags(text, site)[3]


def level(text, ratio=1.0, site="bunjang", seller=None):
    d = {"description": text, "seller": seller} if seller is not None else None
    return scam.assess(item(desc=text, ratio=ratio, site=site), d)["risk"]["level"]


class TextRules(unittest.TestCase):
    """카테고리별로 대표 문구가 걸리는지"""
    CASES = {
        "messenger": ["카톡 주세요", "카.톡 아이디 abcd12", "오픈채팅으로 연락", "텔레그램 문의", "인스타 디엠 주세요", "아이디: scam_123"],
        "phone": ["010-1234-5678", "공일공 일이삼사", "0l0 1234 5678"],
        "sms": ["문자 주세요", "전화 문의 바랍니다"],
        "external_link": ["https://bit.ly/x 참고", "safe-pay.shop 에서 결제"],
        "fake_safepay": ["안전결제 링크 보내드릴게요", "네이버페이 안전결제로 진행", "결제창 보내드릴게요"],
        "prepay": ["선입금 부탁드립니다", "입금 확인 후 발송", "먼저 입금해 주세요"],
        "avoid_safepay": ["계좌이체시 2만원 할인", "수수료 아끼려고 이체로", "번개페이 안됩니다"],
        "pay_app": ["토스로 보내주세요", "카카오페이 송금 가능"],
        "urgency": ["다른 분이 입금 대기중이라", "선착순 입금순으로 판매"],
        "third_party": ["동생 계좌로 입금", "지인 부탁으로 대리판매", "명의가 다를 수 있어요"],
        "id_bait": ["신분증 사진 보내드릴게요", "주민등록증 인증해드림"],
        "trust_claim": ["사기 아닙니다", "믿고 거래하세요"],
        "parcel_only": ["택배거래만 가능", "직거래 불가"],
        "distant": ["지금 출장 중이라", "지방이라 직거래 어려워요"],
        "counterfeit": ["정품급 퀄리티", "미러급", "레플리카입니다"],
        "authenticity_unknown": ["정품 여부는 모릅니다"],
        "lookalike": ["jmw 블로우셋 [다이슨에어랩스타일]", "샤넬 st 가방"],
        "part_item": ["에어팟 프로2 오른쪽 유닛", "에어팟 프로 2세대 라이트닝 본체", "[정품] 프로 2세대 8핀 본체 에어팟"],
        "locked": ["아이클라우드 잠김", "할부 잔여 있음", "분실폰", "아이폰15 프로맥스 1TB 잠금", "잠금폰 판매"],
        "disclosed_defect": ["수리이력 있음", "사설 액정 교체"],
        "meet_ok": ["직거래 환영합니다"],
        "safepay_ok": ["안전결제 가능해요", "번개페이 환영"],
        "proof": ["닉네임 인증 사진 첨부", "구매 영수증 있어요"],
    }

    def test_each_rule(self):
        for rid, texts in self.CASES.items():
            for t in texts:
                with self.subTest(rule=rid, text=t):
                    self.assertIn(rid, hits(t))

    def test_clean_text(self):
        s, why, look, h = scam.text_flags("깨끗하게 사용했습니다. 배터리 90%, 채팅 주세요.")
        self.assertEqual((s, why, look), (0, [], []))

    def test_real_product_names_not_lookalike(self):
        for t in ["다이슨 에어랩 멀티 스타일러", "에어랩 스타일러 컴플리트"]:
            with self.subTest(text=t):
                self.assertNotIn("lookalike", hits(t))

    def test_combo_needs_signal(self):
        # 조합 규칙은 신호 없이 싼 가격만으로는 '위험'이 되지 않아야 한다
        self.assertNotEqual(level("상태 좋아요", ratio=0.6), "위험")

    def test_tv_is_not_telegram(self):
        self.assertNotIn("messenger", hits("삼성 텔레비전 리모컨 포함"))


class Negation(unittest.TestCase):
    """'카톡 안 해요'처럼 부정한 문장은 걸리지 않아야 한다"""

    def test_negated(self):
        for t in ["카톡 안 받아요, 앱 채팅으로만", "선입금 절대 안 받습니다", "카톡 사절", "정품급 아님 ... 가품 아닙니다"]:
            with self.subTest(text=t):
                h = hits(t)
                self.assertFalse({"messenger", "prepay"} & h, h)

    def test_not_negated(self):
        self.assertIn("messenger", hits("카톡 주시면 안내해 드려요"))


class RealFalsePositives(unittest.TestCase):
    """실제 매물에서 잘못 걸렸던 문장 (회귀 테스트)"""

    def test_refund_guarantee_is_not_counterfeit(self):
        for t in ["가품일시 세배보상해 드려요", "가품시 200% 환불", "사설 감정에서 가품으로 판정될 경우 100% 환불",
                  "가품·위생·불량 걱정 없는 100% 정품"]:
            with self.subTest(text=t):
                h = hits(t)
                self.assertNotIn("counterfeit", h)
                self.assertIn("refund_guarantee", h)

    def test_bunjang_pay_safe(self):
        h = hits("번개페이 안전결제(택배) 및 직거래 모두 가능합니다")
        self.assertNotIn("avoid_safepay", h)
        self.assertIn("safepay_ok", h)

    def test_theft_check_done(self):
        self.assertNotIn("locked", hits("분실·도난 조회도 완료했고 선택약정 조회 완료"))

    def test_partial_item_skips_price(self):
        it = scam.assess(item(title="에어팟 프로2 오른쪽 유닛", ratio=0.4))
        self.assertEqual(it["risk"]["score"], 0)

    def test_unreliable_market_price(self):
        it = item(title="샤넬 클래식 카드홀더", ratio=0.4)
        it["_reliable"] = False
        r = scam.assess(it)["risk"]
        self.assertEqual(r["level"], "양호")

    def test_defect_disclosed_blocks_bait_combo(self):
        self.assertNotEqual(level("본체 고장, 통교체 필요. 문자 주세요", ratio=0.5), "위험")


class NotWholeProduct(unittest.TestCase):
    """완제품이 아닌 글: 가격 비교·최저가 추천에서 빠져야 한다 (실제 매물 사례)"""

    def flags(self, title, desc=""):
        return scam.text_flags(title + "\n" + desc, None, title)[3]

    def test_accessory_title(self):
        self.assertIn("accessory", self.flags("아이폰 15프로맥스 틸타 풀셋"))
        self.assertIn("accessory", self.flags("아이폰 15 프로 케이스"))

    def test_bundle_is_not_accessory(self):
        for t in ["아이패드 미니6 + 케이스", "아이패드 미니6 케이스 포함", "아이폰 15 프로 256 풀박스"]:
            with self.subTest(t=t):
                self.assertNotIn("accessory", self.flags(t))
        self.assertNotIn("accessory", self.flags("아이폰 15 프로", "케이스 드려요, 필름 부착"))

    def test_keyword_stuffing(self):
        self.assertIn("multi_model", self.flags("아이폰17e 판매합니다 +13,14,15,16,프로시리즈"))
        self.assertNotIn("multi_model", self.flags("아이폰 15 프로 128/256"))

    def test_not_whole_has_no_price_score(self):
        r = scam.assess(item(title="아이폰 15프로맥스 틸타 풀셋", ratio=0.36))["risk"]
        self.assertEqual(r["score"], 0)


class Extraction(unittest.TestCase):
    def test_phone_and_account(self):
        _, _, look, _ = scam.text_flags("문자 010-1234-5678 / 국민 123456-01-234567 선입금")
        self.assertIn({"type": "전화번호", "value": "01012345678"}, look)
        self.assertIn({"type": "계좌번호", "value": "123456-01-234567"}, look)


class Combos(unittest.TestCase):
    def test_fake_safepay_alone_is_danger(self):
        self.assertEqual(level("네이버페이 안전결제 링크 보내드릴게요"), "위험")

    def test_bait_plus_offplatform(self):
        self.assertEqual(level("토스로 보내주세요", ratio=0.5), "위험")
        self.assertNotEqual(level("토스로 보내주세요", ratio=1.0), "위험")

    def test_bait_plus_new_account(self):
        self.assertEqual(level("상태 좋아요", ratio=0.5,
                               seller={"join_date": days_ago(3), "reviews": 5, "sales": 5}), "위험")

    def test_third_party_scam(self):
        self.assertEqual(level("지인 부탁으로 대리판매, 계좌로 입금해 주세요"), "위험")

    def test_locked_cheap(self):
        self.assertEqual(level("아이클라우드 잠김", ratio=0.6), "위험")

    def test_counterfeit_cheap(self):
        self.assertEqual(level("정품급 미러 제품", ratio=0.6), "위험")

    def test_new_item_cheap_bonus(self):
        r1 = scam.assess(item(desc="미개봉 새상품", ratio=0.6))["risk"]["score"]
        r2 = scam.assess(item(desc="사용감 있음", ratio=0.6))["risk"]["score"]
        self.assertEqual(r1 - r2, 15)

    def test_daangn_parcel_only_weighs_more(self):
        b = scam.text_flags("택배거래만 해요", "bunjang")[0]
        d = scam.text_flags("택배거래만 해요", "daangn")[0]
        self.assertGreater(d, b)


class Sellers(unittest.TestCase):
    def test_normal_listing_is_ok(self):
        it = scam.assess(item(desc="배터리 89%, 생활기스 있어요", ratio=0.95),
                         {"description": "배터리 89%, 생활기스 있어요", "seller": GOOD_SELLER})
        self.assertEqual(it["risk"]["level"], "양호")
        self.assertTrue(it["risk"]["checked"])
        self.assertTrue(it["risk"]["good"])

    def test_accessory_price_not_penalized(self):
        it = scam.assess(item(title="아이폰 15 프로 케이스", ratio=0.05, tag="의심"))
        self.assertEqual(it["risk"]["score"], 0)

    def test_bunjang_many_products_no_review(self):
        _, why, h = scam.seller_flags("bunjang", {"join_date": days_ago(200), "reviews": 0, "sales": 0, "products": 25})
        self.assertIn("many_products", h)

    def test_daangn_manner(self):
        bad = {"description": "", "seller": {"manner": 32.1, "articles": 1}}
        self.assertEqual(scam.assess(item(site="daangn", ratio=0.6), bad)["risk"]["level"], "주의")
        self.assertEqual(scam.assess(item(site="daangn", ratio=0.5), bad)["risk"]["level"], "위험")
        _, _, h = scam.seller_flags("daangn", {"manner": 36.5, "articles": 1})
        self.assertIn("new_account", h)

    def test_joongna_no_review_no_safepay(self):
        it = scam.assess(item(site="joongna"),
                         {"description": "", "seller": {"reviews": 0, "rating": 0, "safe_pay": False}})
        self.assertIn("안전결제 미지원", [x["text"] for x in it["risk"]["reasons"]])

    def test_short_desc_expensive(self):
        _, _, h = scam.seller_flags("bunjang", GOOD_SELLER, price=900000, desc="팝니다")
        self.assertIn("short_desc", h)


if __name__ == "__main__":
    unittest.main()
