"""ข้อ 9 — 40.02 ÷ 6 = 6.67 (option 2).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 40.02, 'b': 6}
ANSWER = 6.67
VARIANTS = [{'b': 3}, {'a': 54.18}, {'a': 9.45, 'b': 7}]
TOL = 1e-9


def solve(a=40.02, b=6):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a / b
    return int(v) if v.denominator == 1 else float(v)


def check(a=40.02, b=6):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a / b
    return int(v) if v == v.to_integral_value() else float(v)
