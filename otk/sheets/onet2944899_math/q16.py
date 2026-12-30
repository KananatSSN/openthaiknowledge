"""ข้อ 16 — The slope of L is −1/2, as for x + 2y = 4. The answer is the option number.

``check`` compares the directions; p is the first point."""
from fractions import Fraction

PARAMS = {'p': (1, 2)}
ANSWER = 1
VARIANTS = [{'p': (1, -1)}]


def solve(p=(1, 2)):
    m = Fraction(3 - p[1], -1 - p[0])
    return [Fraction(-1, 2), Fraction(-2), Fraction(1, 2), Fraction(2)].index(m) + 1


def check(p=(1, 2)):
    dx, dy = -1 - p[0], 3 - p[1]
    return next(k for k, (a, b) in enumerate(((1, 2), (2, 1), (1, -2), (2, -1)), 1) if a * dx + b * dy == 0)

