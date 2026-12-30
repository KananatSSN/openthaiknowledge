"""ข้อ 22 — Squares of 21, 12 and 9 cm.

``check`` tries the length of BE; w is the length of BC."""
from fractions import Fraction

PARAMS = {'w': 33}
ANSWER = 3
VARIANTS = [{'w': 34}]


def solve(w=33):
    left = w - Fraction(42, 2)
    small = (42 - 2 * left) / 2
    return left - small


def check(w=33):
    return next(x for x in range(1, w) for c in range(1, w) if 2 * (x + c) + 2 * c == 42 and 2 * (w - x - c) == 42)

