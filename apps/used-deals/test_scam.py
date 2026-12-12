"""사기 판별 규칙 테스트: python3 -m unittest test_scam"""
import unittest
from datetime import datetime, timedelta, timezone

import scam


def item(title="아이폰 15 프로 128", desc="", site="bunjang", ratio=1.0, tag=""):
    return {"site": site, "title": title, "_desc": desc, "ratio": ratio, "tag": tag}


def days_ago(n):
    return (datetime.now(timezone.utc) - timedelta(days=n)).isoformat()


GOOD_SELLER = {"join_date": days_ago(900), "reviews": 50, "rating": 4.9, "sales": 60}


class TextRules(unittest.TestCase):
    def test_kakao_and_fake_safepay(self):
        s, why, _, _ = scam.text_flags("직거래 어렵고 카톡 주시면 네이버페이 안전결제 링크 보내드릴게요")
        self.assertGreaterEqual(s, 75)
        self.assertTrue(any("메신저" in w for w in why))
        self.assertTrue(any("안전결제" in w for w in why))

    def test_phone_extracted(self):
        s, why, look, _ = scam.text_flags("문자 주세요 010-1234-5678")
        self.assertEqual(look[0], {"type": "전화번호", "value": "01012345678"})
        self.assertGreaterEqual(s, 20)

    def test_account_extracted(self):
        _, why, look, _ = scam.text_flags("선입금 후 발송합니다 국민 123456-01-234567")
        self.assertIn({"type": "계좌번호", "value": "123456-01-234567"}, look)
        self.assertTrue(any("선입금" in w for w in why))

    def test_external_link(self):
        s, why, _, _ = scam.text_flags("자세한 사진은 https://bit.ly/abc 참고")
        self.assertTrue(any("외부 사이트" in w for w in why))

    def test_clean_text(self):
        s, why, look, _ = scam.text_flags("깨끗하게 사용했습니다. 직거래 선호, 채팅 주세요.")
        self.assertEqual((s, why, look), (0, [], []))

    def test_defect_disclosure_lowers(self):
        s, _, _, good = scam.text_flags("수리이력 있음, 사설 액정 교체")
        self.assertLess(s, 0)
        self.assertTrue(good)


class Assess(unittest.TestCase):
    def test_classic_scam_is_danger(self):
        # 시세 절반 + 카톡 유도 + 새 계정
        it = scam.assess(item(desc="택배거래만 가능, 카톡 주세요", ratio=0.5),
                         {"description": "택배거래만 가능, 카톡 주세요",
                          "seller": {"join_date": days_ago(5), "reviews": 0, "rating": 0, "sales": 0}})
        self.assertEqual(it["risk"]["level"], "위험")

    def test_bait_price_with_messenger_forced_danger(self):
        it = scam.assess(item(desc="오픈채팅으로 연락주세요", ratio=0.45))
        self.assertEqual(it["risk"]["level"], "위험")

    def test_normal_listing_is_ok(self):
        it = scam.assess(item(desc="배터리 89%, 생활기스 있어요", ratio=0.95),
                         {"description": "배터리 89%, 생활기스 있어요", "seller": GOOD_SELLER})
        self.assertEqual(it["risk"]["level"], "양호")
        self.assertTrue(it["risk"]["checked"])

    def test_accessory_price_not_penalized(self):
        it = scam.assess(item(title="아이폰 15 프로 케이스", ratio=0.05, tag="의심"))
        self.assertEqual(it["risk"]["score"], 0)

    def test_daangn_low_manner(self):
        bad = {"description": "", "seller": {"manner": 32.1, "articles": 1}}
        self.assertEqual(scam.assess(item(site="daangn", ratio=0.6), bad)["risk"]["level"], "주의")
        self.assertEqual(scam.assess(item(site="daangn", ratio=0.5), bad)["risk"]["level"], "위험")

    def test_joongna_no_review_no_safepay(self):
        it = scam.assess(item(site="joongna"),
                         {"description": "", "seller": {"reviews": 0, "rating": 0, "safe_pay": False}})
        self.assertIn("안전결제 미지원", it["risk"]["reasons"])


if __name__ == "__main__":
    unittest.main()
