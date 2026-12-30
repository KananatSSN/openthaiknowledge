"""ข้อ 22 — 5 + 6 = 7 + 2 · 2.

``check`` tries the numbers of days of each kind; r is the 7 rainy days."""
from fractions import Fraction

PARAMS = {'r': 7}
ANSWER = 9
VARIANTS = [{'r': 9}]


def solve(r=7):
    return r + Fraction(5 + 6 - r, 2)


def check(r=7):
    for fine in range(6):
        wet_noon, wet_morning = 5 - fine, 6 - fine
        if wet_noon + wet_morning == r:
            return fine + r
    return None

