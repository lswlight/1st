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
        ("아이폰 15 프로", "아이폰15프로맥스", True),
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


if __name__ == "__main__":
    unittest.main()
