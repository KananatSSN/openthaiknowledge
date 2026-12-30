"""ข้อ 26 — 15/56 − 9/56.

``check`` tries the distance; d is the difference."""
from fractions import Fraction

PARAMS = {'d': 24}
ANSWER = 224
VARIANTS = [{'d': 30}]


def solve(d=24):
    left = (1 - Fraction(1, 4)) * (1 - Fraction(3, 7))
    return d / (left * (Fraction(5, 8) - Fraction(3, 8)))


def check(d=24):
    for x in range(56, 9999, 56):
        left = x - x // 4
        left -= left // 7 * 3
        third = left // 8 * 5
        if third - (left - third) == d:
            return x

