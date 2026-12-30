"""ข้อ 19 — 24 for boxing and 17 for football.

``check`` tries the numbers; b is the number for both."""
from fractions import Fraction

PARAMS = {'b': 15}
ANSWER = 26
VARIANTS = [{'b': 20}]


def solve(b=15):
    boxing = b / Fraction(5, 8)
    return boxing + (boxing - 7) - b


def check(b=15):
    return next(x + (x - 7 - b) for x in range(b, 999) if 8 * b == 5 * x)

