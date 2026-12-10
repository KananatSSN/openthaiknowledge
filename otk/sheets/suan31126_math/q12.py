"""ข้อ 12 — A ⊕ B = 5 − 5/7 = 30/7 and then 7 − 7 ÷ 30/7 = 7 − 49/30 = 5 11/30.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': 5, 'b': 7}
ANSWER = 161 / 30
VARIANTS = [{'a': 3}, {'b': 4}, {'a': 2, 'b': 9}]
TOL = 1e-12


def solve(a=5, b=7):
    op = lambda x, y: x - x / y
    return float(op(Fraction(b), op(Fraction(a), Fraction(b))))


def check(a=5, b=7):
    op = lambda x, y: x - x / y
    return op(float(b), op(float(a), float(b)))
