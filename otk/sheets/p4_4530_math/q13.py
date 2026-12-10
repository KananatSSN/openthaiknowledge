"""ข้อ 13 — 2.5 + 2.8 = 5.3 litres (option 2).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 2.5, 'b': 2.8}
ANSWER = 5.3
VARIANTS = [{'b': 1.75}, {'a': 3.9}, {'a': 0.6, 'b': 0.45}]
TOL = 1e-9


def solve(a=2.5, b=2.8):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a + b
    return int(v) if v.denominator == 1 else float(v)


def check(a=2.5, b=2.8):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a + b
    return int(v) if v == v.to_integral_value() else float(v)
