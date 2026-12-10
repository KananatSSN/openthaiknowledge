"""ข้อ 8 — 8 : 10 = 80 : 100 = 80% (option 4).

The answer is the percentage. ``check`` divides in floats."""

from fractions import Fraction

PARAMS = {'a': 8, 'b': 10}
ANSWER = 80
VARIANTS = [{'a': 3}, {'b': 40}, {'a': 9, 'b': 12}]
TOL = 1e-9


def solve(a=8, b=10):
    v = Fraction(100 * a, b)
    return int(v) if v.denominator == 1 else float(v)


def check(a=8, b=10):
    return a / b * 100
