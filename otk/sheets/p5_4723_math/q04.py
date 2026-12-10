"""ข้อ 4 — 625.41 − 178.318 = 447.092 (option 1).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 625.41, 'b': 178.318}
ANSWER = 447.092
VARIANTS = [{'b': 25.025}, {'a': 700.07}, {'a': 81.2, 'b': 9.875}]
TOL = 1e-9


def solve(a=625.41, b=178.318):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a - b
    return int(v) if v.denominator == 1 else float(v)


def check(a=625.41, b=178.318):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a - b
    return int(v) if v == v.to_integral_value() else float(v)
