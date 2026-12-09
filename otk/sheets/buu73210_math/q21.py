"""ข้อ 21 — ต้องการ 200,000 บาท ใน 5 ปี ฝากทุก 3 เดือน 5% ต่อปี ทบต้นรายไตรมาส: payment = 200,000 × 0.0125/((1.0125)²⁰ − 1)
= 8,864.08 บาท.

The answer is that payment, rounded to satang. ``check`` finds it by bisection on the quarter-by-quarter balance."""

from ._money import bisect, deposits

PARAMS = {"s": 200000.0, "r": 0.05, "years": 5}
ANSWER = 8864.08
VARIANTS = [{"years": 10}, {"r": 0.02}, {"s": 50000.0, "years": 2}]
TOL = 1e-9


def solve(s=200000.0, r=0.05, years=5):
    i, n = r / 4, 4 * years
    return round(s * i / ((1 + i) ** n - 1), 2)


def check(s=200000.0, r=0.05, years=5):
    return round(bisect(lambda a: deposits(a, r / 4, 4 * years) - s, 0.0, s), 2)
