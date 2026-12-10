"""ข้อ 21 — 6,275.50 − 3,869.25 = 2,406.25 baht for water.

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 6275.5, 'b': 3869.25}
ANSWER = 2406.25
VARIANTS = [{'b': 4012.75}, {'a': 7000}, {'a': 980.4, 'b': 125.15}]
TOL = 1e-9


def solve(a=6275.5, b=3869.25):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a - b
    return int(v) if v.denominator == 1 else float(v)


def check(a=6275.5, b=3869.25):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a - b
    return int(v) if v == v.to_integral_value() else float(v)
