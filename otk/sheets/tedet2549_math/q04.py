"""ข้อ 4 — 3 bottles cost 180 baht.

``check`` tries the price; s is the shortage 90."""
from fractions import Fraction

PARAMS = {'s': 90}
ANSWER = 450
VARIANTS = [{'s': 60}]


def solve(s=90):
    return 6 * Fraction(90 + s, 3) + 90


def check(s=90):
    return next(6 * p + 90 for p in range(1, 1000) if 6 * p + 90 == 9 * p - s)

