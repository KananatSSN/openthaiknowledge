"""ข้อ 8 — 40.8 ÷ 12 = 3.4 (option 1).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 40.8, 'b': 12}
ANSWER = 3.4
VARIANTS = [{'b': 8}, {'a': 50.4}, {'a': 7.35, 'b': 5}]
TOL = 1e-9


def solve(a=40.8, b=12):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a / b
    return int(v) if v.denominator == 1 else float(v)


def check(a=40.8, b=12):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a / b
    return int(v) if v == v.to_integral_value() else float(v)
