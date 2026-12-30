"""ข้อ 15 — s² + 14s = 120.

``check`` tries the lengths; w is the 120."""
from math import sqrt

PARAMS = {'w': 120}
ANSWER = 6
VARIANTS = [{'w': 176}]


def solve(w=120):
    return sqrt(49 + w) - 7


def check(w=120):
    return next(s for s in range(1, 100) if s * s + 4 * s * 7 / 2 == w)

