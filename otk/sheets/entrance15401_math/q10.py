"""ข้อ 10 — x + yi = (5 + 3i)(2 + 3i)/13 = (1 + 21i)/13.

``check`` solves 2x + 3y = 5 and −3x + 2y = 3."""
from fractions import Fraction as F

PARAMS = {'c': 5}                               # c + 3i
ANSWER = F(22, 13)
VARIANTS = [{'c': 2}]


def solve(c=5):
    return F(2 * c - 9 + 3 * c + 6, 13)


def check(c=5):
    y = F(2 * 3 + 3 * c, 13)
    x = (c - 3 * y) / 2
    return x + y if -3 * x + 2 * y == 3 else None
