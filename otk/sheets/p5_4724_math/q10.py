"""ข้อ 10 — 6/7 of 20 km is driven, so 1/7 of 20 = 20/7 = 2 6/7 km are left (option 3). The answer is total × (1 − a/b), entered as x = total, y = 1 − a/b.

x and y are (whole, numerator, denominator). The answer is the product in lowest terms as (numerator, denominator), or a whole number. ``check`` multiplies the improper-fraction numerators and denominators in integers."""

from fractions import Fraction

PARAMS = {'x': (20, 0, 1), 'y': (0, 1, 7)}
ANSWER = (20, 7)
VARIANTS = [{'x': (21, 0, 1)}, {'y': (0, 2, 9)}, {'x': (35, 0, 1), 'y': (0, 3, 8)}]


def solve(x=(20, 0, 1), y=(0, 1, 7)):
    v = (x[0] + Fraction(x[1], x[2])) * (y[0] + Fraction(y[1], y[2]))
    v = Fraction(v)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(x=(20, 0, 1), y=(0, 1, 7)):
    p = (x[0] * x[2] + x[1]) * (y[0] * y[2] + y[1])
    d = x[2] * y[2]
    g = max(k for k in range(1, d + 1) if p % k == 0 and d % k == 0)
    return (p // g, d // g) if d // g != 1 else p // g
