"""ข้อ 7 — Four thirds of 15.

``check`` tries the length; f is the length of fa."""
from fractions import Fraction

PARAMS = {'f': 15}
ANSWER = 20
VARIANTS = [{'f': 18}]


def solve(f=15):
    return f / Fraction(3, 4)


def check(f=15):
    return next(x for x in range(1, 999) if 3 * x == 4 * f)

