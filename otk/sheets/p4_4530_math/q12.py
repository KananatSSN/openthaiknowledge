"""ข้อ 12 — 18,500 − 2,525.50 − 6,500 = 9,474.50 baht (option 2).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 18500, 'b': 2525.5, 'c': 6500}
ANSWER = 9474.5
VARIANTS = [{'b': 3120.75}, {'a': 21000}, {'a': 9800, 'b': 1250.25, 'c': 3000}]
TOL = 1e-9


def solve(a=18500, b=2525.5, c=6500):
    a, b, c = Fraction(str(a)), Fraction(str(b)), Fraction(str(c))
    v = a - b - c
    return int(v) if v.denominator == 1 else float(v)


def check(a=18500, b=2525.5, c=6500):
    getcontext().prec = 50
    a, b, c = Decimal(str(a)), Decimal(str(b)), Decimal(str(c))
    v = a - b - c
    return int(v) if v == v.to_integral_value() else float(v)
