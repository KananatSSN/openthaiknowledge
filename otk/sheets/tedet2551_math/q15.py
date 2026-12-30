"""ข้อ 15 — 5x = 3y gives x = 3 and y = 5.

``check`` tries all digits; k is the 5 on the right."""
from fractions import Fraction

PARAMS = {'k': 5}
ANSWER = 35
VARIANTS = [{'k': 6}]


def solve(k=5):
    return min(10 * x + Fraction((20 - 3 * k) * x, k - 2) for x in range(1, 10) if (20 - 3 * k) * x % (k - 2) == 0)


def check(k=5):
    return min(10 * x + y for x in range(1, 10) for y in range(1, 10) if 2 * (10 * x + y) == k * (3 * x + y))

