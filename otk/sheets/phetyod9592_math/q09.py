"""ข้อ 9 — C(8, 2) · 3/C(20, 3) = 84/1140 = 7/95.

``check`` adds the orders of drawing one at a time."""
from fractions import Fraction
from math import comb

PARAMS = {'white': 3}
ANSWER = 7 / 95
VARIANTS = [{'white': 4}]


def solve(white=3):
    return comb(8, 2) * white / comb(17 + white, 3)


def check(white=3):
    n = 17 + white
    return float(3 * Fraction(8, n) * Fraction(7, n - 1) * Fraction(white, n - 2))
