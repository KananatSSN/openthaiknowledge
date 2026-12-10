"""ข้อ 12 — (785.947 − 624.552) − 33.77 = 127.625 (option 3).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 785.947, 'b': 624.552, 'c': 33.77}
ANSWER = 127.625
VARIANTS = [{'c': 9.9}, {'a': 900.001}, {'a': 50.5, 'b': 20.25, 'c': 1.125}]
TOL = 1e-9


def solve(a=785.947, b=624.552, c=33.77):
    a, b, c = Fraction(str(a)), Fraction(str(b)), Fraction(str(c))
    v = (a - b) - c
    return int(v) if v.denominator == 1 else float(v)


def check(a=785.947, b=624.552, c=33.77):
    getcontext().prec = 50
    a, b, c = Decimal(str(a)), Decimal(str(b)), Decimal(str(c))
    v = (a - b) - c
    return int(v) if v == v.to_integral_value() else float(v)
