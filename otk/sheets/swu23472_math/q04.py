"""ข้อ 4 — 4/8 + 8/4 = 1/2 + 2 = 5/2.

The answer is A △ B. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': 4, 'b': 8}
ANSWER = 2.5
VARIANTS = [{'b': 12}, {'a': 3, 'b': 6}, {'a': 5}]
TOL = 1e-12


def solve(a=4, b=8):
    return float(Fraction(a, b) + Fraction(b, a))


def check(a=4, b=8):
    return a / b + b / a
