"""ข้อ 1 — 371.225 + 459.169 = 830.394 (option 3).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 371.225, 'b': 459.169}
ANSWER = 830.394
VARIANTS = [{'b': 128.807}, {'a': 95.36}, {'a': 4.008, 'b': 0.997}]
TOL = 1e-9


def solve(a=371.225, b=459.169):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a + b
    return int(v) if v.denominator == 1 else float(v)


def check(a=371.225, b=459.169):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a + b
    return int(v) if v == v.to_integral_value() else float(v)
