"""ข้อ 9 — 18,300 → 20,000 บาท ใน 6 เดือน: r = (20,000 − 18,300)/(18,300 × 0.5) = 18.58% ต่อปี.

The answer is r in percent, rounded to 2 decimals. ``check`` finds r by bisection."""

from ._money import bisect

PARAMS = {"p": 18300.0, "s": 20000.0, "months": 6}
ANSWER = 18.58
VARIANTS = [{"months": 12}, {"s": 19000.0}, {"p": 10000.0, "s": 10450.0, "months": 9}]
TOL = 1e-9


def solve(p=18300.0, s=20000.0, months=6):
    return round(100 * (s - p) / (p * months / 12), 2)


def check(p=18300.0, s=20000.0, months=6):
    return round(100 * bisect(lambda r: p * (1 + r * months / 12) - s, 0.0, 10.0), 2)
