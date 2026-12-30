"""ข้อ 18 — 12.5 · 14/25 = 7.

``check`` takes the fruit trees away; a is the 12.5."""
from fractions import Fraction

PARAMS = {'a': 12.5}
ANSWER = 7
TOL = 1e-09
VARIANTS = [{'a': 37.5}]


def solve(a=12.5):
    return a * 14 / 25


def check(a=12.5):
    land = Fraction(a)
    return land - land * Fraction(11, 25)

