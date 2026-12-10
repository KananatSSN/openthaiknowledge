"""ข้อ 16 — 44.45 ÷ (4.445 × 50) = 0.2 (option 1).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 44.45, 'b': 4.445, 'c': 50}
ANSWER = 0.2
VARIANTS = [{'c': 20}, {'a': 88.9}, {'a': 6.3, 'b': 1.4, 'c': 9}]
TOL = 1e-9


def solve(a=44.45, b=4.445, c=50):
    a, b, c = Fraction(str(a)), Fraction(str(b)), Fraction(str(c))
    v = a / (b * c)
    return int(v) if v.denominator == 1 else float(v)


def check(a=44.45, b=4.445, c=50):
    getcontext().prec = 50
    a, b, c = Decimal(str(a)), Decimal(str(b)), Decimal(str(c))
    v = a / (b * c)
    return int(v) if v == v.to_integral_value() else float(v)
