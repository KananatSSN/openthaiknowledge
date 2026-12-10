"""ข้อ 15 — 326.16 ÷ 36 + 237.17 = 246.23 (option 1).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 326.16, 'b': 36, 'c': 237.17}
ANSWER = 246.23
VARIANTS = [{'b': 12}, {'c': 0.03}, {'a': 50.4, 'b': 7, 'c': 1.5}]
TOL = 1e-9


def solve(a=326.16, b=36, c=237.17):
    a, b, c = Fraction(str(a)), Fraction(str(b)), Fraction(str(c))
    v = (a / b) + c
    return int(v) if v.denominator == 1 else float(v)


def check(a=326.16, b=36, c=237.17):
    getcontext().prec = 50
    a, b, c = Decimal(str(a)), Decimal(str(b)), Decimal(str(c))
    v = (a / b) + c
    return int(v) if v == v.to_integral_value() else float(v)
