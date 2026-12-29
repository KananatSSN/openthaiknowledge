"""ข้อ 71 — The radius is 7√2, so the area is 22/7 · 98 = 308.

The side is k√2. ``check`` takes π/4 of the square."""
from fractions import Fraction

PARAMS = {'k': 14}
ANSWER = 308
VARIANTS = [{'k': 28}, {'k': 7}, {'k': 42}]


def solve(k=14):
    return Fraction(22, 7) * Fraction(k * k * 2, 4)


def check(k=14):
    side = k * 2 ** 0.5
    return 11 / 14 * side * side
