"""ข้อ 27 — The outline has 2 · 51 sides.

``check`` adds the sides that stay visible; n is the 50 rhombuses."""
from fractions import Fraction

PARAMS = {'n': 50}
ANSWER = 134
VARIANTS = [{'n': 33}]


def solve(n=50):
    return Fraction(13668, 2 * (n + 1))


def check(n=50):
    # upper outline: a whole side at both ends and two halves between neighbours
    halves = 2 + 2
    for _ in range(n - 1):
        halves += 2
    return next(Fraction(s, 1) for s in range(1, 10000) if 2 * halves * s == 2 * 13668)

