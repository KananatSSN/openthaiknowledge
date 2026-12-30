"""ข้อ 12 — 38% are 342.

``check`` finds 1%; n is the number of roses that are not red."""
from fractions import Fraction

PARAMS = {'n': 342}
ANSWER = 72
VARIANTS = [{'n': 380}]


def solve(n=342):
    return Fraction(n, 14 + 9 + 8 + 7) * 8


def check(n=342):
    return next(8 * k for k in range(1, 999) if k * (100 - 62) == n)

