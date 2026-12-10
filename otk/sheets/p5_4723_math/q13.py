"""ข้อ 13 — 42.03 + 33.42 × 5.5 = 225.84 (option 2).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 42.03, 'b': 33.42, 'c': 5.5}
ANSWER = 225.84
VARIANTS = [{'c': 2.5}, {'a': 7.7}, {'a': 1.25, 'b': 8.8, 'c': 0.4}]
TOL = 1e-9


def solve(a=42.03, b=33.42, c=5.5):
    a, b, c = Fraction(str(a)), Fraction(str(b)), Fraction(str(c))
    v = a + (b * c)
    return int(v) if v.denominator == 1 else float(v)


def check(a=42.03, b=33.42, c=5.5):
    getcontext().prec = 50
    a, b, c = Decimal(str(a)), Decimal(str(b)), Decimal(str(c))
    v = a + (b * c)
    return int(v) if v == v.to_integral_value() else float(v)
