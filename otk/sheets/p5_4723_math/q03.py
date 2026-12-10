"""ข้อ 3 — 363.87 − 163.105 = 200.765 (option 4).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 363.87, 'b': 163.105}
ANSWER = 200.765
VARIANTS = [{'b': 99.999}, {'a': 500.1}, {'a': 42.3, 'b': 17.456}]
TOL = 1e-9


def solve(a=363.87, b=163.105):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a - b
    return int(v) if v.denominator == 1 else float(v)


def check(a=363.87, b=163.105):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a - b
    return int(v) if v == v.to_integral_value() else float(v)
