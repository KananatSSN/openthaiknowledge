"""ข้อ 8 — y = 4x, so 10x = 80, x = 8, y = 32 and the sum is 40.

x : y = 1 : k and 3y − 2x = c. ``check`` searches whole x."""
from fractions import Fraction

PARAMS = {'k': 4, 'c': 80}
ANSWER = 40
VARIANTS = [{'k': 2}, {'c': 30}, {'k': 6, 'c': 48}]


def solve(k=4, c=80):
    return Fraction(c * (1 + k), 3 * k - 2)


def check(k=4, c=80):
    return next(x + k * x for x in range(1, 1000) if 3 * k * x - 2 * x == c)
