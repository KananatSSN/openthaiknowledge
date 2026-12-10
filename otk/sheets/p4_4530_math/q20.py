"""ข้อ 20 — 200 − 54.50 = 145.50 baht change (option 3).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 200, 'b': 54.5}
ANSWER = 145.5
VARIANTS = [{'b': 87.25}, {'a': 500}, {'a': 100, 'b': 63.75}]
TOL = 1e-9


def solve(a=200, b=54.5):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a - b
    return int(v) if v.denominator == 1 else float(v)


def check(a=200, b=54.5):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a - b
    return int(v) if v == v.to_integral_value() else float(v)
