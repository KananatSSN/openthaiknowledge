"""ข้อ 28 — 1 + 5 parts are 90°.

``check`` tries the angle; k is the number of times."""
from fractions import Fraction

PARAMS = {'k': 5}
ANSWER = 15
VARIANTS = [{'k': 4}]


def solve(k=5):
    return Fraction(90, k + 1)


def check(k=5):
    return next(x for x in range(1, 90) if x + k * x == 90)

