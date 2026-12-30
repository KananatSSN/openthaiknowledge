"""ข้อ 24 — 5/8 of 240.

``check`` tries the number; n is the number of marbles."""
from fractions import Fraction

PARAMS = {'n': 240}
ANSWER = 150
VARIANTS = [{'n': 320}]


def solve(n=240):
    return n * (1 - Fraction(3, 8))


def check(n=240):
    return next(r for r in range(n) if 8 * (n - r) == 3 * n)

