"""ข้อ 10 — 320 and 260.

``check`` balances both; s is the number in the north."""
from fractions import Fraction

PARAMS = {'s': 560}
ANSWER = 290
VARIANTS = [{'s': 580}]


def solve(s=560):
    return Fraction(s - 240 + 260, 2)


def check(s=560):
    green = next(x for x in range(0, 999, 10) if 240 + x == s)
    return next(m for m in range(999) if green - m == m - 260)

