"""ข้อ 8 — 2 · 6 + 12 · 10.

``check`` adds the five faces; h is the 10 cm."""
from fractions import Fraction

PARAMS = {'h': 10}
ANSWER = 132
VARIANTS = [{'h': 12}]


def solve(h=10):
    return 12 + 12 * h


def check(h=10):
    faces = [Fraction(3 * 4, 2)] * 2 + [3 * h, 4 * h, 5 * h]
    return sum(faces)

