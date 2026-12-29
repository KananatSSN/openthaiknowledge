"""ข้อ 38 — 85% is 850 baht, so the full price is 1,000 baht.

``check`` tries prices."""
from fractions import Fraction

PARAMS = {'percent': 15, 'sale': 850}
ANSWER = 1000
VARIANTS = [{'percent': 20, 'sale': 640}, {'sale': 340}, {'percent': 5, 'sale': 1140}]


def solve(percent=15, sale=850):
    return Fraction(100 * sale, 100 - percent)


def check(percent=15, sale=850):
    return next(p for p in range(1, 10_000) if 100 * p - percent * p == 100 * sale)
