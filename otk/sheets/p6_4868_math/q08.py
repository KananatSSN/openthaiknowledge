"""ข้อ 8 — 4 : 5 = 80 : 100 = 80% (option 4).

The answer is the percentage. ``check`` divides in floats."""

from fractions import Fraction

PARAMS = {'a': 4, 'b': 5}
ANSWER = 80
VARIANTS = [{'a': 3}, {'b': 8}, {'a': 7, 'b': 20}]
TOL = 1e-9


def solve(a=4, b=5):
    v = Fraction(100 * a, b)
    return int(v) if v.denominator == 1 else float(v)


def check(a=4, b=5):
    return a / b * 100
