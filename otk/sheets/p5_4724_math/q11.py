"""ข้อ 11 — giving away 2/5 of 16/21 rai leaves 3/5 × 16/21 = 16/35 rai (option 1). The answer is x × (1 − 2/5), entered as y = 3/5.

x and y are (whole, numerator, denominator). The answer is the product in lowest terms as (numerator, denominator), or a whole number. ``check`` multiplies the improper-fraction numerators and denominators in integers."""

from fractions import Fraction

PARAMS = {'x': (0, 16, 21), 'y': (0, 3, 5)}
ANSWER = (16, 35)
VARIANTS = [{'y': (0, 2, 3)}, {'x': (0, 10, 21)}, {'x': (1, 1, 4), 'y': (0, 4, 5)}]


def solve(x=(0, 16, 21), y=(0, 3, 5)):
    v = (x[0] + Fraction(x[1], x[2])) * (y[0] + Fraction(y[1], y[2]))
    v = Fraction(v)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(x=(0, 16, 21), y=(0, 3, 5)):
    p = (x[0] * x[2] + x[1]) * (y[0] * y[2] + y[1])
    d = x[2] * y[2]
    g = max(k for k in range(1, d + 1) if p % k == 0 and d % k == 0)
    return (p // g, d // g) if d // g != 1 else p // g
