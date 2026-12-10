"""ข้อ 11 — 3 3/4 rai in 4 equal plots is 15/16 rai each (option 2).

x and y are (whole, numerator, denominator). The answer is the quotient in lowest terms as (numerator, denominator), or a whole number. ``check`` multiplies the improper-fraction numerators and denominators in integers (dividing by flipping y)."""

from fractions import Fraction

PARAMS = {'x': (3, 3, 4), 'y': (4, 0, 1)}
ANSWER = (15, 16)
VARIANTS = [{'y': (5, 0, 1)}, {'x': (5, 1, 2)}, {'x': (2, 2, 3), 'y': (3, 0, 1)}]


def solve(x=(3, 3, 4), y=(4, 0, 1)):
    v = (x[0] + Fraction(x[1], x[2])) / (y[0] + Fraction(y[1], y[2]))
    v = Fraction(v)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(x=(3, 3, 4), y=(4, 0, 1)):
    p = (x[0] * x[2] + x[1]) * y[2]
    d = x[2] * (y[0] * y[2] + y[1])
    g = max(k for k in range(1, d + 1) if p % k == 0 and d % k == 0)
    return (p // g, d // g) if d // g != 1 else p // g
