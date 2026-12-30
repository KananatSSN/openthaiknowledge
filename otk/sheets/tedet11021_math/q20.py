"""ข้อ 20 — 34 leaves are left.

``check`` tries the number; n is the number of leaves."""
from fractions import Fraction

PARAMS = {'n': 97}
ANSWER = 17
VARIANTS = [{'n': 93}]


def solve(n=97):
    return Fraction(n - 17 - 16 - 2 * 15, 2)


def check(n=97):
    return next(s for s in range(99) if sum([1] * 17 + [2] * 15 + [1] * 16 + [2] * s) == n)

