"""ข้อ 4 — With y = 0 the second equation says a = b.

``check`` finds both numbers; c is the coefficient of x in the second equation."""
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = 0
VARIANTS = [{'c': 3}]


def solve(c=1):
    return Fraction(-5, 2) * (c - 1)


def check(c=1):
    b = next(Fraction(i, 2) for i in range(-60, 60) if -2 * Fraction(i, 2) == 5)
    a = c * b + 3 * 0
    return a - b

