"""ข้อ 9 — 72 sweets are 4/9.

``check`` tries the size; n is the number of sweets."""
from fractions import Fraction

PARAMS = {'n': 84}
ANSWER = 162
VARIANTS = [{'n': 42}]


def solve(n=84):
    return n * Fraction(6, 7) * Fraction(9, 4)


def check(n=84):
    return next(x for x in range(9, 999, 9) if x // 9 * 4 == n - n // 7)

