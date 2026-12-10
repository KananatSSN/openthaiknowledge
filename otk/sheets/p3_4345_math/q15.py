"""ข้อ 15 — 671.25 ÷ 5 = 134.25 baht each (option 4).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 671.25, 'b': 5}
ANSWER = 134.25
VARIANTS = [{'b': 3}, {'a': 540.5}, {'a': 98.4, 'b': 4}]
TOL = 1e-9


def solve(a=671.25, b=5):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a / b
    return int(v) if v.denominator == 1 else float(v)


def check(a=671.25, b=5):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a / b
    return int(v) if v == v.to_integral_value() else float(v)
