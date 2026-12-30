"""ข้อ 19 — Sides of 7 cm: 6 and 10.

``check`` tries the numbers; p is the greater perimeter."""
from fractions import Fraction

PARAMS = {'p': 70}
ANSWER = 16
VARIANTS = [{'p': 66}]


def solve(p=70):
    side = Fraction(p - 42, 4)
    return (42 + p) / side


def check(p=70):
    return next(2 * n + 4 for n in range(3, 99) if 42 * (n + 4) == p * n)

