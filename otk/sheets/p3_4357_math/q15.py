"""ข้อ 15 — 3 × 425.25 = 1,275.75 baht (option 2).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 425.25, 'b': 3}
ANSWER = 1275.75
VARIANTS = [{'b': 4}, {'a': 399.5}, {'a': 12.75, 'b': 6}]
TOL = 1e-9


def solve(a=425.25, b=3):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a * b
    return int(v) if v.denominator == 1 else float(v)


def check(a=425.25, b=3):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a * b
    return int(v) if v == v.to_integral_value() else float(v)
