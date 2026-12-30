"""ข้อ 15 — 38,883 ÷ 39.

``check`` tries the number of euros; c is the change."""
from fractions import Fraction

PARAMS = {'c': 17}
ANSWER = 997
VARIANTS = [{'c': 56}]


def solve(c=17):
    return Fraction(38900 - c, 39)


def check(c=17):
    return next(n for n in range(1, 1000) if 39 * n + c == 38900)

