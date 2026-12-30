"""ข้อ 13 — AH = 12, so the area is 25 · 12.

``check`` finds the sides first; b is the 9."""
from math import sqrt

PARAMS = {'b': 9}
ANSWER = 300
VARIANTS = [{'b': 4}]


def solve(b=9):
    return (b + 16) * sqrt(16 * b)


def check(b=9):
    ab, ad = sqrt(b * (b + 16)), sqrt(16 * (b + 16))
    return round(ab * ad, 9)

