"""ข้อ 19 — 88 − (4 − 3) − 4 · 3.

``check`` adds the parts between the circles; w is the 7 m."""
from fractions import Fraction

PARAMS = {'w': 7}
ANSWER = 75
VARIANTS = [{'w': 8}]


def solve(w=7):
    whole = (w + 4) * (4 + 4) - (4 - 3)
    return whole - 4 * 3


def check(w=7):
    centres = (w + 2) * (4 + 2)                  # the rectangle of the four centres
    border = 2 * (w + 2) + 2 * (4 + 2)           # strips 1 m wide outside it
    return centres + border - 4 * Fraction(3, 4) - 8 * Fraction(3, 4)   # a quarter of each circle inside, two in the strips

