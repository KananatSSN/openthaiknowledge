"""ข้อ 6 — 5 1/4 dozen at 21 1/3 baht a dozen cost 21/4 × 64/3 = 112 baht (option 2).

x and y are (whole, numerator, denominator). The answer is the product in lowest terms as (numerator, denominator), or a whole number. ``check`` multiplies the improper-fraction numerators and denominators in integers."""

from fractions import Fraction

PARAMS = {'x': (5, 1, 4), 'y': (21, 1, 3)}
ANSWER = 112
VARIANTS = [{'x': (3, 3, 4)}, {'y': (18, 2, 3)}, {'x': (2, 1, 2), 'y': (12, 4, 5)}]


def solve(x=(5, 1, 4), y=(21, 1, 3)):
    v = (x[0] + Fraction(x[1], x[2])) * (y[0] + Fraction(y[1], y[2]))
    v = Fraction(v)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(x=(5, 1, 4), y=(21, 1, 3)):
    p = (x[0] * x[2] + x[1]) * (y[0] * y[2] + y[1])
    d = x[2] * y[2]
    g = max(k for k in range(1, d + 1) if p % k == 0 and d % k == 0)
    return (p // g, d // g) if d // g != 1 else p // g
