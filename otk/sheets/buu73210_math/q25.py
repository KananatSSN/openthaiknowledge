"""ข้อ 25 — เงินได้ 1,000,000 บาท ซื้อ LTF 200,000 บาท; the deduction is the purchase capped at 15% of income and at 500,000:
min(200,000, 150,000, 500,000) = 150,000 บาท.

The answer is 150,000. ``check`` raises the deduction 1,000 baht at a time while every cap allows it."""


PARAMS = {"income": 1000000.0, "bought": 200000.0}
ANSWER = 150000.0
VARIANTS = [{"bought": 100000.0}, {"income": 5000000.0, "bought": 900000.0}, {"income": 400000.0}]
TOL = 1e-6


def solve(income=1000000.0, bought=200000.0):
    return min(bought, 0.15 * income, 500000.0)


def check(income=1000000.0, bought=200000.0):
    d = 0.0
    while d + 1000 <= bought and d + 1000 <= 0.15 * income and d + 1000 <= 500000:
        d += 1000
    return d
