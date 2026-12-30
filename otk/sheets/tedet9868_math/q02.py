"""ข้อ 2 — 4 of the 10 columns.

``check`` counts squares; c is the number of shaded columns."""
from fractions import Fraction

PARAMS = {'c': 4}
ANSWER = 40
VARIANTS = [{'c': 3}]


def solve(c=4):
    return Fraction(c, 10) * 100


def check(c=4):
    return sum(x < c for y in range(4) for x in range(10)) * 100 / 40

