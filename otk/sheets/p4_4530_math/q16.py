"""ข้อ 16 — 750 − 395.50 = 354.50 baht short (option 4).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 395.5, 'b': 750}
ANSWER = 354.5
VARIANTS = [{'a': 420.25}, {'b': 900}, {'a': 12.75, 'b': 30}]
TOL = 1e-9


def solve(a=395.5, b=750):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = b - a
    return int(v) if v.denominator == 1 else float(v)


def check(a=395.5, b=750):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = b - a
    return int(v) if v == v.to_integral_value() else float(v)
