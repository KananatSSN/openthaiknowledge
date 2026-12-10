"""ข้อ 17 — (413.46 + 467.49) ÷ 7 = 125.85 (option 4).

The answer is the value. ``solve`` works in exact fractions; ``check`` works in 50-digit decimal arithmetic."""

from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'a': 413.46, 'b': 467.49, 'c': 7}
ANSWER = 125.85
VARIANTS = [{'c': 3}, {'b': 6.54}, {'a': 12.5, 'b': 7.5, 'c': 8}]
TOL = 1e-9


def solve(a=413.46, b=467.49, c=7):
    a, b, c = Fraction(str(a)), Fraction(str(b)), Fraction(str(c))
    v = (a + b) / c
    return int(v) if v.denominator == 1 else float(v)


def check(a=413.46, b=467.49, c=7):
    getcontext().prec = 50
    a, b, c = Decimal(str(a)), Decimal(str(b)), Decimal(str(c))
    v = (a + b) / c
    return int(v) if v == v.to_integral_value() else float(v)
