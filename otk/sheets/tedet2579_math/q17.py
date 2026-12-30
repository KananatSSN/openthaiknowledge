"""ข้อ 17 — 64h³ = 144h² gives h = 9/4.

``check`` searches the quarters; m is the 8."""
from fractions import Fraction

PARAMS = {'m': 8}
ANSWER = 729
VARIANTS = [{'m': 2}]


def solve(m=8):
    h = Fraction(2 * (m + 1), m)
    return m * m * h ** 3


def check(m=8):
    for i in range(1, 400):
        h = Fraction(i, 4)
        r = m * h
        if r * r * h == 2 * r * r + 2 * r * h:
            return r * r * h
    return None

