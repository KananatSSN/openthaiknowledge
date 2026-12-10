"""ข้อ 14 — จอย has 425.25 − 75.57 = 349.68 baht, so together 425.25 + 349.68 = 774.93 baht (option 4).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 425.25, 'b': 75.57}
ANSWER = 774.93
VARIANTS = [{'b': 50.5}, {'a': 380.75}, {'a': 99.99, 'b': 0.99}]
TOL = 1e-9


def solve(a=425.25, b=75.57):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a + (a - b)
    return int(v) if v.denominator == 1 else float(v)


def check(a=425.25, b=75.57):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a + (a - b)
    return int(v) if v == v.to_integral_value() else float(v)
