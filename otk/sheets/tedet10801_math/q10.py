"""ข้อ 10 — 8 + 8 + 6 + 6 and the four corners.

``check`` counts the squares of a larger board; w is the longer side."""
from fractions import Fraction

PARAMS = {'w': 56}
ANSWER = 32
VARIANTS = [{'w': 63}]


def solve(w=56):
    return 2 * Fraction(w, 7) + 2 * Fraction(42, 7) + 4


def check(w=56):
    return sum(x in (-7, w) or y in (-7, 42) for x in range(-7, w + 1, 7) for y in range(-7, 43, 7))

