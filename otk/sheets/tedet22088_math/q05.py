"""ข้อ 5 — 15.45 · h = 123.6.

``check`` splits the shape in a rectangle and a triangle; s is ten times the area."""
from fractions import Fraction

PARAMS = {'s': 1236}
ANSWER = 8
VARIANTS = [{'s': 1545}]


def solve(s=1236):
    return Fraction(2 * s, 135 + 174)


def check(s=1236):
    return next(h for h in range(1, 99) if Fraction(135 * h) + Fraction((174 - 135) * h, 2) == s)

