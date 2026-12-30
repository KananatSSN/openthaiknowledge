"""ข้อ 1 — 150 g of water.

``check`` pours water out; f is the weight of the full glass."""
from fractions import Fraction

PARAMS = {'f': 400}
ANSWER = 250
VARIANTS = [{'f': 500}]


def solve(f=400):
    return 100 + Fraction(f - 100, 2)


def check(f=400):
    a, b = 100, f
    while a < b:
        a, b = a + 1, b - 1
    return a

