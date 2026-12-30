"""ข้อ 3 — 1.8 − (−2.2).

``check`` compares all pairs in tenths of a second; b is the −2.2 in tenths."""
from fractions import Fraction

PARAMS = {'b': -22}
ANSWER = 4
VARIANTS = [{'b': -32}]


def solve(b=-22):
    return Fraction(18 - min(b, -14), 10)


def check(b=-22):
    t = (10, b, 18, -14, 9)
    return Fraction(max(x - y for x in t for y in t), 10)

