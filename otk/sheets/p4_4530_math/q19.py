"""ข้อ 19 — 0.50 + 12.25 = 12.75 km (option 3).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 0.5, 'b': 12.25}
ANSWER = 12.75
VARIANTS = [{'b': 8.5}, {'a': 1.25}, {'a': 2.08, 'b': 15.4}]
TOL = 1e-9


def solve(a=0.5, b=12.25):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a + b
    return int(v) if v.denominator == 1 else float(v)


def check(a=0.5, b=12.25):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a + b
    return int(v) if v == v.to_integral_value() else float(v)
