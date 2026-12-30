"""ข้อ 9 — 83.30 baht each.

``check`` buys one after the other; m is the money."""
from fractions import Fraction

PARAMS = {'m': 250}
ANSWER = 3
VARIANTS = [{'m': 350}]


def solve(m=250):
    return m // (Fraction(238, 100) * 35)


def check(m=250):
    satang, pieces = 100 * m, 0
    while satang >= 238 * 35:
        satang -= 238 * 35
        pieces += 1
    return pieces

