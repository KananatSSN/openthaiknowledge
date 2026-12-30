"""ข้อ 3 — 0 = −3 · 4/3 + h.

``check`` finds k first; m is the 3 of −3x."""
from fractions import Fraction

PARAMS = {'m': 3}
ANSWER = 4
VARIANTS = [{'m': 6}]


def solve(m=3):
    return Fraction(4 * m, 3)


def check(m=3):
    k = (1 - Fraction(4 * m, 3) / 5) / 2
    return -m * 0 + 5 * (1 - 2 * k)

