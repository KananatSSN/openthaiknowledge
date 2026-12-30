"""ข้อ 6 — 2 · 4.

``check`` takes a blue strip of 1 cm; b is the 4 in 1/4."""
from fractions import Fraction

PARAMS = {'b': 4}
ANSWER = 8
VARIANTS = [{'b': 3}]


def solve(b=4):
    return 1 / (Fraction(1, 2) * Fraction(1, b))


def check(b=4):
    blue = 1
    red = blue * b
    yellow = red + red
    return yellow // blue

