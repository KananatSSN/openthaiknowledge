"""ข้อ 7 — 3,476.50 − 340.25 = 3,136.25 baht today (option 3).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 3476.5, 'b': 340.25}
ANSWER = 3136.25
VARIANTS = [{'b': 476.5}, {'a': 4000.75}, {'a': 125.25, 'b': 99.5}]
TOL = 1e-9


def solve(a=3476.5, b=340.25):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a - b
    return int(v) if v.denominator == 1 else float(v)


def check(a=3476.5, b=340.25):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a - b
    return int(v) if v == v.to_integral_value() else float(v)
