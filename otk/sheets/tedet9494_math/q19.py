"""ข้อ 19 — Boards of 12 by 9.

``check`` tries the sides; p is the perimeter of a board."""
from fractions import Fraction

PARAMS = {'p': 42}
ANSWER = 114
VARIANTS = [{'p': 56}]


def solve(p=42):
    long, short = Fraction(4 * p, 14), Fraction(3 * p, 14)
    return 2 * (3 * long + long + short)


def check(p=42):
    return next(2 * (4 * b + b + a) for a in range(1, p) for b in range(1, a) if 2 * (a + b) == p and 3 * a == 4 * b)

