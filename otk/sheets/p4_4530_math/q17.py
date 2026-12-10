"""ข้อ 17 — 0.25 + 5.50 = 5.75 kg (option 1).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 0.25, 'b': 5.5}
ANSWER = 5.75
VARIANTS = [{'b': 7.25}, {'a': 0.4}, {'a': 1.05, 'b': 3.95}]
TOL = 1e-9


def solve(a=0.25, b=5.5):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a + b
    return int(v) if v.denominator == 1 else float(v)


def check(a=0.25, b=5.5):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a + b
    return int(v) if v == v.to_integral_value() else float(v)
