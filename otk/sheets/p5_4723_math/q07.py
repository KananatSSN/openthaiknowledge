"""ข้อ 7 — 8.56 × 1,000 = 8,560 (option 3).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 8.56, 'b': 1000}
ANSWER = 8560
VARIANTS = [{'b': 100}, {'a': 0.047}, {'a': 12.3456, 'b': 10}]
TOL = 1e-9


def solve(a=8.56, b=1000):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a * b
    return int(v) if v.denominator == 1 else float(v)


def check(a=8.56, b=1000):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a * b
    return int(v) if v == v.to_integral_value() else float(v)
