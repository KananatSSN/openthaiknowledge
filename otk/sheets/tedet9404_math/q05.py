"""ข้อ 5 — 2 · 6 · 4.

``check`` tries the length; p is the perimeter of the base."""
from fractions import Fraction

PARAMS = {'p': 16}
ANSWER = 48
VARIANTS = [{'p': 18}]


def solve(p=16):
    return 2 * (Fraction(p, 2) - 2) * 4


def check(p=16):
    return next(2 * x * 4 for x in range(1, 100) if 2 + x + 2 + x == p)

