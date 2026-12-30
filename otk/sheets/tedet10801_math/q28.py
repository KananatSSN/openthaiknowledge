"""ข้อ 28 — Twelve have a younger one, nine of them girls.

``check`` tries the number; g is the number of girls."""
from fractions import Fraction

PARAMS = {'g': 18}
ANSWER = 16
VARIANTS = [{'g': 20}]


def solve(g=18):
    return 13 + (7 + 5 - Fraction(g, 2))


def check(g=18):
    return next(b for b in range(13, 99) if g / 2 + (b - 13) == 7 + 5)

