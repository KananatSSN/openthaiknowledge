"""ข้อ 5 — 3 1/6 litres shared among 6: 3 1/6 ÷ 6 = 19/36 litre (option 2). The answer is the value of that number sentence.

x and y are (whole, numerator, denominator). The answer is the quotient in lowest terms as (numerator, denominator), or a whole number. ``check`` multiplies the improper-fraction numerators and denominators in integers (dividing by flipping y)."""

from fractions import Fraction

PARAMS = {'x': (3, 1, 6), 'y': (6, 0, 1)}
ANSWER = (19, 36)
VARIANTS = [{'y': (5, 0, 1)}, {'x': (4, 1, 3)}, {'x': (2, 1, 2), 'y': (4, 0, 1)}]


def solve(x=(3, 1, 6), y=(6, 0, 1)):
    v = (x[0] + Fraction(x[1], x[2])) / (y[0] + Fraction(y[1], y[2]))
    v = Fraction(v)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(x=(3, 1, 6), y=(6, 0, 1)):
    p = (x[0] * x[2] + x[1]) * y[2]
    d = x[2] * (y[0] * y[2] + y[1])
    g = max(k for k in range(1, d + 1) if p % k == 0 and d % k == 0)
    return (p // g, d // g) if d // g != 1 else p // g
