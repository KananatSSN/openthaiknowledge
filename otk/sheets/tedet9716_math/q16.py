"""ข้อ 16 — 0.8p = 132.

``check`` tries the prices; c is the 120."""
from fractions import Fraction

PARAMS = {'c': 120}
ANSWER = 165
VARIANTS = [{'c': 80}]


def solve(c=120):
    return Fraction(c * 11, 8)


def check(c=120):
    return next(p for p in range(1, 10000) if 80 * p >= 110 * c)

