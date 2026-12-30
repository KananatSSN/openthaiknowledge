"""ข้อ 15 — −5 = 4a + 3 gives a = −2.

``check`` tries the values of a; c is the −5."""
from fractions import Fraction

PARAMS = {'c': -5}
ANSWER = 4
VARIANTS = [{'c': -1}]


def solve(c=-5):
    return 6 + Fraction(c - 3, 4)


def check(c=-5):
    return next(2 * 3 + a for a in range(-30, 0) if a * (0 - 2) ** 2 + 3 == c)

