"""ข้อ 20 — 1,234 ÷ 16 + 45.78 × 9.75 = 523.48, which is 523.5 to 1 decimal place (option 3).

The answer is the value rounded half up to 1 decimal place. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

import math
from decimal import Decimal, getcontext, ROUND_HALF_UP
from fractions import Fraction

PARAMS = {'a': 1234, 'b': 16, 'c': 45.78, 'd': 9.75}
ANSWER = 523.5
VARIANTS = [{'d': 2.25}, {'b': 7}, {'a': 100, 'b': 3, 'c': 1.07, 'd': 0.6}]
TOL = 1e-9


def solve(a=1234, b=16, c=45.78, d=9.75):
    a, b, c, d = Fraction(str(a)), Fraction(str(b)), Fraction(str(c)), Fraction(str(d))
    v = (a / b) + (c * d)
    v = Fraction(math.floor(v * 10 ** 1 + Fraction(1, 2)), 10 ** 1)
    return int(v) if v.denominator == 1 else float(v)


def check(a=1234, b=16, c=45.78, d=9.75):
    getcontext().prec = 50
    a, b, c, d = Decimal(str(a)), Decimal(str(b)), Decimal(str(c)), Decimal(str(d))
    v = (a / b) + (c * d)
    v = v.quantize(Decimal(1).scaleb(-1), rounding=ROUND_HALF_UP)
    return int(v) if v == v.to_integral_value() else float(v)
