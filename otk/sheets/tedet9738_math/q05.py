"""ข้อ 5 — A quarter.

``check`` uses the ratio to the first machine; n is the third number."""
from fractions import Fraction

PARAMS = {'n': 52}
ANSWER = 13
VARIANTS = [{'n': 64}]


def solve(n=52):
    return n * Fraction(9, 2) / 18


def check(n=52):
    tenths = n * 75 / 30
    return tenths / 10

