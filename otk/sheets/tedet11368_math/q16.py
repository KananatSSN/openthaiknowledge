"""ข้อ 16 — 18 inside and 12 outside.

``check`` tries the number; d is the difference."""
from fractions import Fraction

PARAMS = {'d': 6}
ANSWER = 3
VARIANTS = [{'d': 8}]


def solve(d=6):
    return Fraction(30 + d, 2) - 8 - 7


def check(d=6):
    return next(x for x in range(11) if (8 + 7 + x) - (2 + 3 + (10 - x)) == d)

