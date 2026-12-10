"""ข้อ 6 — 3 2/5 km at 15 baht a kilometre cost 51 baht (option 2).

x and y are (whole, numerator, denominator). The answer is the product in lowest terms as (numerator, denominator), or a whole number. ``check`` multiplies the improper-fraction numerators and denominators in integers."""

from fractions import Fraction

PARAMS = {'x': (3, 2, 5), 'y': (15, 0, 1)}
ANSWER = 51
VARIANTS = [{'x': (4, 3, 5)}, {'y': (20, 0, 1)}, {'x': (2, 1, 4), 'y': (12, 0, 1)}]


def solve(x=(3, 2, 5), y=(15, 0, 1)):
    v = (x[0] + Fraction(x[1], x[2])) * (y[0] + Fraction(y[1], y[2]))
    v = Fraction(v)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(x=(3, 2, 5), y=(15, 0, 1)):
    p = (x[0] * x[2] + x[1]) * (y[0] * y[2] + y[1])
    d = x[2] * y[2]
    g = max(k for k in range(1, d + 1) if p % k == 0 and d % k == 0)
    return (p // g, d // g) if d // g != 1 else p // g
