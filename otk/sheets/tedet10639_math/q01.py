"""ข้อ 1 — x = 11/7 and y = 10/7.

``check`` tries sevenths; c is the 10."""
from fractions import Fraction

PARAMS = {'c': 10}
ANSWER = 3
VARIANTS = [{'c': 17}]


def solve(c=10):
    return Fraction(11 + c, 7)


def check(c=10):
    return next(x + y for x in (Fraction(k, 7) for k in range(1, 200)) for y in (Fraction(k, 7) for k in range(1, 200)) if x * 7 == 11 and y * 7 == c)

