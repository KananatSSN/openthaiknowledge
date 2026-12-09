"""ข้อ 17 — ต้องการ 200,000 บาท ใน 10 ปี 6% ทบต้นทุก 3 เดือน: P = 200,000/(1.015)⁴⁰ = 110,252.46 บาท.

The answer is P, rounded to satang. ``check`` finds P by bisection on the quarter-by-quarter balance."""

from ._money import bisect, grow

PARAMS = {"s": 200000.0, "r": 0.06, "years": 10, "m": 4}
ANSWER = 110252.46
VARIANTS = [{"years": 5}, {"m": 12}, {"s": 50000.0, "r": 0.03}]
TOL = 1e-9


def solve(s=200000.0, r=0.06, years=10, m=4):
    return round(s / (1 + r / m) ** (m * years), 2)


def check(s=200000.0, r=0.06, years=10, m=4):
    return round(bisect(lambda p: grow(p, r / m, m * years) - s, 0.0, s), 2)
