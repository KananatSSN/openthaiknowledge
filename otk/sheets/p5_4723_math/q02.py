"""ข้อ 2 — 582.376 + 401.999 = 984.375 (option 2).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 582.376, 'b': 401.999}
ANSWER = 984.375
VARIANTS = [{'b': 17.625}, {'a': 99.001}, {'a': 0.555, 'b': 12.45}]
TOL = 1e-9


def solve(a=582.376, b=401.999):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a + b
    return int(v) if v.denominator == 1 else float(v)


def check(a=582.376, b=401.999):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a + b
    return int(v) if v == v.to_integral_value() else float(v)
