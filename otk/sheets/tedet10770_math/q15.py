"""ข้อ 15 — 70 pounds.

``check`` tries the ball; w is the weight in tenths of a kilogram."""
from fractions import Fraction

PARAMS = {'w': 315}
ANSWER = 7
VARIANTS = [{'w': 360}]


def solve(w=315):
    return Fraction(w, 10) * (2 + Fraction(2, 9)) / 10


def check(w=315):
    return next(p for p in range(1, 99) if 10 * p * 9 * 10 == 20 * w)

