"""ข้อ 5 — 39.17 × 6.2 = 242.854 (option 2).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 39.17, 'b': 6.2}
ANSWER = 242.854
VARIANTS = [{'b': 3.5}, {'a': 12.06}, {'a': 4.75, 'b': 0.8}]
TOL = 1e-9


def solve(a=39.17, b=6.2):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a * b
    return int(v) if v.denominator == 1 else float(v)


def check(a=39.17, b=6.2):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a * b
    return int(v) if v == v.to_integral_value() else float(v)
