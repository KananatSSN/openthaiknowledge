"""ข้อ 4 — 7 by 5.

``check`` tries the sides; s is the area of the square."""
from fractions import Fraction
from math import isqrt

PARAMS = {'s': 64}
ANSWER = 35
VARIANTS = [{'s': 4}]


def solve(s=64):
    side = isqrt(s)
    return Fraction(side + 6, 2) * Fraction(side + 7, 3)


def check(s=64):
    return next(x * y for x in range(1, 99) for y in range(1, 99) if 2 * x - 6 == 3 * y - 7 > 0 and (2 * x - 6) ** 2 == s)

