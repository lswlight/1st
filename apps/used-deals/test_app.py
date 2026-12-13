"""검색어 일치 테스트: python3 -m unittest test_app"""
import unittest

import app


class Matches(unittest.TestCase):
    CASES = [
        ("아이패드 미니 6", "아이패드 미니 5 256GB", False),   # 256의 6
        ("아이패드 미니 6", "아이패드미니6 64g", True),
        ("아이패드 미니 6", "아이패드 미니6세대", True),
        ("에어팟 프로 2", "에어팟프로1세대 A2190", False),      # A2190의 2
        ("에어팟 프로 2", "에어팟 프로2 c타입", True),
        ("아이폰 15 프로", "아이폰15프로맥스", False),
        ("아이폰 15 프로", "아이폰 15 pro 128", False),
        ("다이슨 에어랩", "다이슨에어랩 컴플리트", True),
        ("아이폰 15 프로", "21.1.15) 12프로 아이폰 공기계", False),  # 날짜 속 15
        ("아이폰 15 프로", "아이폰 15 프로 ios 17.15", True),
    ]

    def test_cases(self):
        for q, t, exp in self.CASES:
            with self.subTest(q=q, t=t):
                self.assertEqual(app.matches(q, t), exp)

class PriceFloor(unittest.TestCase):
    def test_free_only_if_nanum(self):
        ok = app.price_ok
        self.assertTrue(ok({"title": "아이폰 박스 나눔", "price": 0}))
        self.assertTrue(ok({"title": "케이스", "price": 500, "_desc": "필요하신 분 나눔합니다"}))
        self.assertFalse(ok({"title": "아이폰 15 프로", "price": 1000}))
        self.assertFalse(ok({"title": "아이폰 15 프로", "price": 0}))
        self.assertFalse(ok({"title": "아이폰 15 프로 나눔 안해요", "price": 100}))
        self.assertFalse(ok({"title": "아이폰", "price": None}))
        self.assertTrue(ok({"title": "아이폰 15 프로", "price": 1001}))


class Variants(unittest.TestCase):
    def test_variant_models_excluded(self):
        m = app.matches
        self.assertFalse(m("아이폰 15 프로", "아이폰 15 프로맥스 256"))
        self.assertFalse(m("아이폰 15 프로", "iPhone 15 Pro Max"))
        self.assertTrue(m("아이폰 15 프로 맥스", "아이폰 15 프로맥스 256"))
        self.assertFalse(m("갤럭시 s24", "갤럭시 S24 울트라"))
        self.assertFalse(m("갤럭시 s24", "갤럭시 s24+ 256"))
        self.assertFalse(m("갤럭시 s24", "갤럭시 S24 FE"))
        self.assertTrue(m("갤럭시 s24", "갤럭시 S24 256GB 자급제"))

    def test_variant_false_friends(self):
        m = app.matches
        self.assertTrue(m("에어팟 프로 2", "에어팟 프로 2세대 라이트닝"))
        self.assertTrue(m("아이폰 15 프로", "아이폰 15 프로 애플케어플러스"))
        self.assertTrue(m("아이폰 15 프로", "아이폰 15 프로 애플케어+ 남음"))
        self.assertTrue(m("아이패드 미니 6", "아이패드 미니6 64기가"))
        self.assertTrue(m("아이폰 15 프로", "아이폰 15프로 라이트블루 케이스"))


class CrossPost(unittest.TestCase):
    def test_merge_same_title_price_other_site(self):
        a = {"site": "bunjang", "title": "아이폰15프로", "price": 420000, "url": "b"}
        b = {"site": "joongna", "title": "아이폰 15프로!", "price": 420000, "url": "j"}
        c = {"site": "joongna", "title": "아이폰15프로", "price": 430000, "url": "j2"}
        d = {"site": "bunjang", "title": "아이폰15프로", "price": 420000, "url": "b2"}
        out = app.merge_crossposts([a, b, c, d])
        self.assertEqual(len(out), 3)          # b만 a에 합쳐짐, 같은 사이트 d는 별개
        self.assertEqual(a["also"], [{"site": "joongna", "url": "j"}])


if __name__ == "__main__":
    unittest.main()
