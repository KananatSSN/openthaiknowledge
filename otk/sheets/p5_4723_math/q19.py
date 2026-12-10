"""ข้อ 19 — (99.25 ÷ 25) × 6.6 = 26.202, which is 26.20 to 2 decimal places (option 2).

The answer is the value rounded half up to 2 decimal places. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

import math
from decimal import Decimal, getcontext, ROUND_HALF_UP
from fractions import Fraction

PARAMS = {'a': 99.25, 'b': 25, 'c': 6.6}
ANSWER = 26.2
VARIANTS = [{'c': 3.3}, {'b': 7}, {'a': 12.34, 'b': 3, 'c': 1.7}]
TOL = 1e-9


def solve(a=99.25, b=25, c=6.6):
    a, b, c = Fraction(str(a)), Fraction(str(b)), Fraction(str(c))
    v = (a / b) * c
    v = Fraction(math.floor(v * 10 ** 2 + Fraction(1, 2)), 10 ** 2)
    return int(v) if v.denominator == 1 else float(v)


def check(a=99.25, b=25, c=6.6):
    getcontext().prec = 50
    a, b, c = Decimal(str(a)), Decimal(str(b)), Decimal(str(c))
    v = (a / b) * c
    v = v.quantize(Decimal(1).scaleb(-2), rounding=ROUND_HALF_UP)
    return int(v) if v == v.to_integral_value() else float(v)
