"""ข้อ 21 — The segment fills the gap: a triangle with base 14 and height 7.

``check`` adds the areas with the circle; d is the diameter."""
from fractions import Fraction
from math import pi

PARAMS = {'d': 14}
ANSWER = 49
VARIANTS = [{'d': 20}]


def solve(d=14):
    return Fraction(d * d, 4)


def check(d=14):
    r = d / 2
    quarter = pi * r * r / 4
    left = quarter - r * r / 2
    right = d * r - r * r / 2 - quarter
    return round(left + right, 9)

