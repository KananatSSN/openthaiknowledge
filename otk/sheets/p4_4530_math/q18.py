"""ข้อ 18 — 2.25 + 2.68 + 12 = 16.93 kg (option 3).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 2.25, 'b': 2.68, 'c': 12}
ANSWER = 16.93
VARIANTS = [{'c': 9}, {'b': 1.75}, {'a': 0.5, 'b': 3.35, 'c': 4.2}]
TOL = 1e-9


def solve(a=2.25, b=2.68, c=12):
    a, b, c = Fraction(str(a)), Fraction(str(b)), Fraction(str(c))
    v = a + b + c
    return int(v) if v.denominator == 1 else float(v)


def check(a=2.25, b=2.68, c=12):
    getcontext().prec = 50
    a, b, c = Decimal(str(a)), Decimal(str(b)), Decimal(str(c))
    v = a + b + c
    return int(v) if v == v.to_integral_value() else float(v)
