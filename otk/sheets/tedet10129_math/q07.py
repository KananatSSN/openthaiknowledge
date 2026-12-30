"""ข้อ 7 — 21 leaves a day.

``check`` lets the hens eat day by day; t is the number of leaves."""
from fractions import Fraction

PARAMS = {'t': 84}
ANSWER = 4
VARIANTS = [{'t': 105}]


def solve(t=84):
    return Fraction(t, 7 * Fraction(9, 3))


def check(t=84):
    left, days = t, 0
    while left > 0:
        left, days = left - 7 * 3, days + 1
    return days

