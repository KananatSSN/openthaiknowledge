"""ข้อ 11 — 4.75 + 3.25 = 8 m (option 3).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 4.75, 'b': 3.25}
ANSWER = 8
VARIANTS = [{'b': 2.5}, {'a': 6.35}, {'a': 1.08, 'b': 0.92}]
TOL = 1e-9


def solve(a=4.75, b=3.25):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a + b
    return int(v) if v.denominator == 1 else float(v)


def check(a=4.75, b=3.25):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a + b
    return int(v) if v == v.to_integral_value() else float(v)
