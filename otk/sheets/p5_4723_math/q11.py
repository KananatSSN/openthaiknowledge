"""ข้อ 11 — 544 − (196.23 + 89.41) = 258.36 (option 1).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 544, 'b': 196.23, 'c': 89.41}
ANSWER = 258.36
VARIANTS = [{'a': 600}, {'c': 12.07}, {'a': 100, 'b': 45.5, 'c': 3.25}]
TOL = 1e-9


def solve(a=544, b=196.23, c=89.41):
    a, b, c = Fraction(str(a)), Fraction(str(b)), Fraction(str(c))
    v = a - (b + c)
    return int(v) if v.denominator == 1 else float(v)


def check(a=544, b=196.23, c=89.41):
    getcontext().prec = 50
    a, b, c = Decimal(str(a)), Decimal(str(b)), Decimal(str(c))
    v = a - (b + c)
    return int(v) if v == v.to_integral_value() else float(v)
