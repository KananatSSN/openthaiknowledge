"""ข้อ 9 — 40 and 8.

``check`` tries the smaller number; s is the sum."""
from fractions import Fraction

PARAMS = {'s': 48}
ANSWER = 40
VARIANTS = [{'s': 54}]


def solve(s=48):
    return s * Fraction(5, 6)


def check(s=48):
    return next(s - x for x in range(1, s) if s - x == 5 * x)

