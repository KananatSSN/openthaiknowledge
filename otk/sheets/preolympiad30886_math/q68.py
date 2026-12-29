"""ข้อ 68 — 0.12, 0.16, 0.20 is a 3-4-5 triangle times 0.04.

Legs in hundredths. ``check`` tries whole hundredths."""
import math
from fractions import Fraction

PARAMS = {'a': 12, 'b': 16}
ANSWER = Fraction(1, 5)
VARIANTS = [{'a': 9, 'b': 12}, {'a': 5, 'b': 12}, {'a': 24, 'b': 7}]


def solve(a=12, b=16):
    return math.hypot(a / 100, b / 100)


def check(a=12, b=16):
    return Fraction(next(c for c in range(1, 200) if c * c == a * a + b * b), 100)
