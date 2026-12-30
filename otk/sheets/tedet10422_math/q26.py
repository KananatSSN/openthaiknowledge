"""ข้อ 26 — 300 + r + 200 + r = 1,000.

``check`` tries the radius; p is the perimeter."""
from fractions import Fraction

PARAMS = {'p': 1000}
ANSWER = 250
VARIANTS = [{'p': 1100}]


def solve(p=1000):
    return Fraction(p + 100 - 2 * 300, 2)


def check(p=1000):
    return next(r for r in range(101, 999) if 300 + r + (300 + r - 100) == p)

