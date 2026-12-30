"""ข้อ 5 — 80 and 16.

``check`` tries the price; c is the cost."""
from fractions import Fraction

PARAMS = {'c': 80}
ANSWER = 96
VARIANTS = [{'c': 90}]


def solve(c=80):
    return Fraction(c * 120, 100)


def check(c=80):
    return next(p for p in range(c, 3 * c) if 100 * (p - c) == 20 * c)

