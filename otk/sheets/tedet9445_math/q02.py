"""ข้อ 2 — 2a + 4 = 0 and 4b + 12 = 0.

``check`` tries whole numbers; c is the 12."""
from fractions import Fraction

PARAMS = {'c': 12}
ANSWER = 6
VARIANTS = [{'c': 20}]


def solve(c=12):
    return -2 * Fraction(-c, 4)


def check(c=12):
    a = next(a for a in range(-50, 51) if 2 * a + 4 == 0)
    return next(a * b for b in range(-50, 51) if 4 * b + c == 0)

