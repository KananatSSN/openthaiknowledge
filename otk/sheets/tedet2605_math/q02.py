"""ข้อ 2 — The expression is 10x²y³ = 10 · 9 · 8.

``check`` computes the three parts; x is −3."""
from fractions import Fraction

PARAMS = {'x': -3}
ANSWER = 720
VARIANTS = [{'x': -2}]


def solve(x=-3):
    return 10 * x ** 2 * 8


def check(x=-3):
    y = 2
    return Fraction(x ** 2 * y ** 3, 3) / Fraction(5 * x ** 4 * y ** 2, 6) * (5 * x ** 2 * y) ** 2

