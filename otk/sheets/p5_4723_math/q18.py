"""ข้อ 18 — 824.74 − 6.774 × 89 = 221.854 (option 3).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 824.74, 'b': 6.774, 'c': 89}
ANSWER = 221.854
VARIANTS = [{'c': 50}, {'a': 1000}, {'a': 30.5, 'b': 1.25, 'c': 12}]
TOL = 1e-9


def solve(a=824.74, b=6.774, c=89):
    a, b, c = Fraction(str(a)), Fraction(str(b)), Fraction(str(c))
    v = a - (b * c)
    return int(v) if v.denominator == 1 else float(v)


def check(a=824.74, b=6.774, c=89):
    getcontext().prec = 50
    a, b, c = Decimal(str(a)), Decimal(str(b)), Decimal(str(c))
    v = a - (b * c)
    return int(v) if v == v.to_integral_value() else float(v)
