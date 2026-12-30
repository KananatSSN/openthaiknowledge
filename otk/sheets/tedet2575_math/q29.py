"""ข้อ 29 — The field of view is 1/16 as large.

``check`` compares the areas that are seen; m is the 40 times."""
from fractions import Fraction

PARAMS = {'m': 40}
ANSWER = 10
VARIANTS = [{'m': 20}]


def solve(m=40):
    return Fraction(160 * 100, m * m)


def check(m=40):
    side10, side = 1 / 10, 1 / m
    return round(160 * side ** 2 / side10 ** 2, 9)

