"""ข้อ 9 — The half circles have the radius 7: 28 · 31 + 154 = 1022.

``check`` takes the corners away from the whole box; h is the 38."""
from fractions import Fraction

PARAMS = {'h': 38}
ANSWER = 1022
VARIANTS = [{'h': 27}]


def solve(h=38):
    return 28 * (h - 7) + 154


def check(h=38):
    corner = Fraction(49) - Fraction(22, 7) * 49 / 4
    return 28 * h - 4 * corner

