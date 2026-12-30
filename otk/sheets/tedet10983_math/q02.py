"""ข้อ 2 — 5 times 39.

``check`` tries the number; n is the number of marbles."""
from fractions import Fraction

PARAMS = {'n': 312}
ANSWER = 195
VARIANTS = [{'n': 320}]


def solve(n=312):
    return Fraction(5, 8) * n


def check(n=312):
    return next(y for y in range(n) if 8 * y == 5 * n)

