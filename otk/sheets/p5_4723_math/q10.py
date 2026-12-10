"""ข้อ 10 — 13.924 ÷ 59 = 0.236 (option 4).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 13.924, 'b': 59}
ANSWER = 0.236
VARIANTS = [{'b': 4}, {'a': 47.2}, {'a': 2.592, 'b': 36}]
TOL = 1e-9


def solve(a=13.924, b=59):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a / b
    return int(v) if v.denominator == 1 else float(v)


def check(a=13.924, b=59):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a / b
    return int(v) if v == v.to_integral_value() else float(v)
