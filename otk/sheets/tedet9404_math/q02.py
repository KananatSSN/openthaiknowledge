"""ข้อ 2 — 90 ÷ 6.

``check`` tries the base; s is the area."""
from fractions import Fraction

PARAMS = {'s': 90}
ANSWER = 15
VARIANTS = [{'s': 108}]


def solve(s=90):
    return Fraction(s, 6)


def check(s=90):
    return next(b for b in range(1, 200) if 6 * b == s)

