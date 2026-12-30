"""ข้อ 2 — 42 ÷ 3 = 14 and 5/7 of 14.

``check`` takes five of seven equal parts of a third; n is the 42."""
from fractions import Fraction

PARAMS = {'n': 42}
ANSWER = 10
VARIANTS = [{'n': 63}]


def solve(n=42):
    return Fraction(5, 7) * (n // 3)


def check(n=42):
    part = next(p for p in range(1, n) if 7 * 3 * p == n)
    return sum([part] * 5)

