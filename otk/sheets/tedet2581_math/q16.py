"""ข้อ 16 — 100 − 25 − 35 = 40 = 4x.

``check`` tries the days; p is the 35."""
from fractions import Fraction

PARAMS = {'p': 35}
ANSWER = 10
VARIANTS = [{'p': 23}]


def solve(p=35):
    return Fraction(75 - p, 4)


def check(p=35):
    return next(x for x in range(101) if x + 3 * x + 25 + p == 100)

