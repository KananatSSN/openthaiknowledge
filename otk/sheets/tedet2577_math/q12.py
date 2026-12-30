"""ข้อ 12 — 2x − 6y + 2x + 4y = 4x − 2y.

``check`` computes values; k is the 18."""
from fractions import Fraction

PARAMS = {'k': 18}
ANSWER = 2
VARIANTS = [{'k': 9}]


def solve(k=18):
    return 2 - k // 3 + 2 + 4


def check(k=18):
    def f(x, y):
        return Fraction(6 * x * x - k * x * y, 3 * x) - Fraction(4 * x * y + 8 * y * y, -2 * y)
    assert f(4, 6) == 2 * f(2, 3)
    return f(1, 1)

