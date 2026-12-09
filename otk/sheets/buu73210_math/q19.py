"""ข้อ 19 — 100,000 → 122,000 บาท ใน 5 ปี ทบต้นทุก 6 เดือน: r = 2((1.22)^{1/10} − 1) = 4.02% ต่อปี.

The answer is r in percent, rounded to 2 decimals. ``check`` finds r by bisection."""

from ._money import bisect, grow

PARAMS = {"p": 100000.0, "s": 122000.0, "years": 5}
ANSWER = 4.02
VARIANTS = [{"years": 10}, {"s": 150000.0}, {"p": 50000.0, "s": 55000.0, "years": 2}]
TOL = 1e-9


def solve(p=100000.0, s=122000.0, years=5):
    return round(200 * ((s / p) ** (1 / (2 * years)) - 1), 2)


def check(p=100000.0, s=122000.0, years=5):
    return round(200 * bisect(lambda i: grow(p, i, 2 * years) - s, 0.0, 1.0), 2)
