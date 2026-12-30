"""ข้อ 6 — 40 + 50 + 120 = 210.

``check`` works with exact fractions; a is the 200."""
from fractions import Fraction

PARAMS = {'a': 200}
ANSWER = 210
VARIANTS = [{'a': 300}]


def solve(a=200):
    return a // 5 + 50 + 120


def check(a=200):
    return sum((Fraction(a, 5), Fraction(500 * 10, 100), Fraction(60 * 2)))

