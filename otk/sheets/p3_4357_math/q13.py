"""ข้อ 13 — 79.50 + 49.25 = 128.75 baht (option 4).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 79.5, 'b': 49.25}
ANSWER = 128.75
VARIANTS = [{'b': 52.75}, {'a': 85.25}, {'a': 9.9, 'b': 0.35}]
TOL = 1e-9


def solve(a=79.5, b=49.25):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a + b
    return int(v) if v.denominator == 1 else float(v)


def check(a=79.5, b=49.25):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a + b
    return int(v) if v == v.to_integral_value() else float(v)
