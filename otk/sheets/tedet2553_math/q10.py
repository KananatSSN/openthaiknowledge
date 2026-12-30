"""ข้อ 10 — 24 + (6 − 2).

``check`` computes with fractions step by step; a is the 18."""
from fractions import Fraction

PARAMS = {'a': 18}
ANSWER = 28
VARIANTS = [{'a': 36}]


def solve(a=18):
    return -3 * (-2) ** 3 + 6 - a // 9


def check(a=18):
    power = 1
    for _ in range(3):
        power *= -2
    return -(power + power + power) + (6 - Fraction(a, -3 * -3))

