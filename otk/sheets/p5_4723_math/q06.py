"""ข้อ 6 — 203.43 × 1.9 = 386.517 (option 4).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 203.43, 'b': 1.9}
ANSWER = 386.517
VARIANTS = [{'b': 2.7}, {'a': 51.25}, {'a': 8.08, 'b': 12.5}]
TOL = 1e-9


def solve(a=203.43, b=1.9):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a * b
    return int(v) if v.denominator == 1 else float(v)


def check(a=203.43, b=1.9):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a * b
    return int(v) if v == v.to_integral_value() else float(v)
