"""ข้อ 14 — (54.67 − 16.54) × 7.3 = 278.349 (option 4).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 54.67, 'b': 16.54, 'c': 7.3}
ANSWER = 278.349
VARIANTS = [{'c': 2.1}, {'b': 4.67}, {'a': 10.5, 'b': 2.25, 'c': 1.6}]
TOL = 1e-9


def solve(a=54.67, b=16.54, c=7.3):
    a, b, c = Fraction(str(a)), Fraction(str(b)), Fraction(str(c))
    v = (a - b) * c
    return int(v) if v.denominator == 1 else float(v)


def check(a=54.67, b=16.54, c=7.3):
    getcontext().prec = 50
    a, b, c = Decimal(str(a)), Decimal(str(b)), Decimal(str(c))
    v = (a - b) * c
    return int(v) if v == v.to_integral_value() else float(v)
