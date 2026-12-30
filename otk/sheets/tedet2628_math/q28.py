"""ข้อ 28 — 300 g for two carrots.

``check`` tries the weights; b is the 1,700 g."""
from fractions import Fraction

PARAMS = {'b': 1700}
ANSWER = 150
VARIANTS = [{'b': 1600}]


def solve(b=1700):
    return Fraction(b - 1400, 5 - 3)


def check(b=1700):
    return next(x for x in range(1, 1000) if b - 5 * x == 1400 - 3 * x)

