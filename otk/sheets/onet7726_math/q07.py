"""ข้อ 7 — x = 3 and y = 8, so 11.

``check`` searches the whole numbers; c is the 83."""
from fractions import Fraction

PARAMS = {'c': 83}
ANSWER = 11
VARIANTS = [{'c': 217}]


def solve(c=83):
    x = Fraction(11 * c - 73 * 7, 99 + 35)
    return x + (c - 9 * x) / 7


def check(c=83):
    return next(x + y for x in range(-50, 51) for y in range(-50, 51) if 9 * x + 7 * y == c and 5 * x - 11 * y == -73)

