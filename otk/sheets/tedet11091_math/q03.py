"""ข้อ 3 — 10 of 16 triangles.

``check`` adds the rows; f is the area in fifths."""
from fractions import Fraction

PARAMS = {'f': 128}
ANSWER = 16
VARIANTS = [{'f': 160}]


def solve(f=128):
    return Fraction(f, 5) * Fraction(2 + 3 + 5, 16)


def check(f=128):
    # row by row
    small = f / 5 / 16
    return round(sum(small * k for k in (0, 2, 3, 5)), 9)

