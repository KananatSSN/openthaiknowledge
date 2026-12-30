"""ข้อ 25 — 11 + 12 + 13 + 14 + 15.

``check`` tries the first number; s is the sum."""
from fractions import Fraction

PARAMS = {'s': 65}
ANSWER = 11
VARIANTS = [{'s': 75}]


def solve(s=65):
    return Fraction(s - 10, 5)


def check(s=65):
    return next(x for x in range(1, 99) if sum(range(x, x + 5)) == s)

