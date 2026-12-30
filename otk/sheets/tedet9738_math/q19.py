"""ข้อ 19 — 14 of 40 pupils.

``check`` tries the number; f is the number for 10 to 14 minutes."""
from fractions import Fraction

PARAMS = {'f': 6}
ANSWER = 35
VARIANTS = [{'f': 9}]


def solve(f=6):
    return Fraction(40 - f - 8 - Fraction(2 * f, 3) - 5 - 3, 40) * 100


def check(f=6):
    return next(x * 5 / 2 for x in range(41) for y in range(41) if 2 * f == 3 * y and f + 8 + x + y + 5 + 3 == 40)

