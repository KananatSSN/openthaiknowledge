"""ข้อ 15 — 615.25 − 257.50 = 357.75 baht (option 3).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 615.25, 'b': 257.5}
ANSWER = 357.75
VARIANTS = [{'b': 199.75}, {'a': 700.1}, {'a': 48.5, 'b': 12.25}]
TOL = 1e-9


def solve(a=615.25, b=257.5):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a - b
    return int(v) if v.denominator == 1 else float(v)


def check(a=615.25, b=257.5):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a - b
    return int(v) if v == v.to_integral_value() else float(v)
