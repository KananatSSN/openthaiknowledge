"""ข้อ 7 — x = 2 and y = 4.

``check`` searches the fractions; c is the 22."""
from fractions import Fraction

PARAMS = {'c': 22}
ANSWER = 8
VARIANTS = [{'c': 59}]


def solve(c=22):
    x = Fraction(-36 + 5 * c, 37)
    return x * (4 * x + 12) / 5


def check(c=22):
    return next(x * y for x in range(-60, 61) for y in range(-60, 61) if 4 * x - 5 * y == -12 and 5 * x + 3 * y == c)

