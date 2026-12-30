"""ข้อ 15 — 60 parts of 5 minutes.

``check`` tries the length; h is the number of hours."""
from fractions import Fraction

PARAMS = {'h': 5}
ANSWER = 11
VARIANTS = [{'h': 6}]


def solve(h=5):
    return Fraction(h * 60, Fraction(60, 12)) - 14 - 17 - 6 - 12


def check(h=5):
    return next(x for x in range(99) if 5 * (14 + 17 + 6 + x + 12) == 60 * h)

