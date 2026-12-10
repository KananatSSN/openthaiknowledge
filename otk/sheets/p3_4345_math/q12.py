"""ข้อ 12 — 6 boxes at 28.75 baht cost 172.50 baht (option 4).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 28.75, 'b': 6}
ANSWER = 172.5
VARIANTS = [{'b': 8}, {'a': 31.25}, {'a': 12.5, 'b': 7}]
TOL = 1e-9


def solve(a=28.75, b=6):
    a, b = Fraction(str(a)), Fraction(str(b))
    v = a * b
    return int(v) if v.denominator == 1 else float(v)


def check(a=28.75, b=6):
    getcontext().prec = 50
    a, b = Decimal(str(a)), Decimal(str(b))
    v = a * b
    return int(v) if v == v.to_integral_value() else float(v)
