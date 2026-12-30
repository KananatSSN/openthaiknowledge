"""ข้อ 3 — 77 cakes.

``check`` tries the price; s is the money."""
from fractions import Fraction

PARAMS = {'s': 5775}
ANSWER = 75
VARIANTS = [{'s': 6160}]


def solve(s=5775):
    return Fraction(s, 12 + 17 + 14 + 19 + 15)


def check(s=5775):
    return next(p for p in range(1, 999) if sum(p * k for k in (12, 17, 14, 19, 15)) == s)

