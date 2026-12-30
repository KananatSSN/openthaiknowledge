"""ข้อ 7 — 1,430 is 65% of 2,200.

``check`` tries the prices; s is the price 1,430."""
from fractions import Fraction

PARAMS = {'s': 1430}
ANSWER = 770
VARIANTS = [{'s': 1300}]


def solve(s=1430):
    return Fraction(35 * s, 65)


def check(s=1430):
    return next(p - s for p in range(s, 3 * s) if 100 * p - 35 * p == 100 * s)

