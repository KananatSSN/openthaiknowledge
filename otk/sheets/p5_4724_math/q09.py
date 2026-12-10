"""ข้อ 9 — 6 9/14 hours at 21/27 litre an hour drain 31/6 = 5 1/6 litres (option 1).

x and y are (whole, numerator, denominator). The answer is the product in lowest terms as (numerator, denominator), or a whole number. ``check`` multiplies the improper-fraction numerators and denominators in integers."""

from fractions import Fraction

PARAMS = {'x': (6, 9, 14), 'y': (0, 21, 27)}
ANSWER = (31, 6)
VARIANTS = [{'y': (0, 14, 27)}, {'x': (4, 1, 2)}, {'x': (2, 2, 3), 'y': (0, 3, 4)}]


def solve(x=(6, 9, 14), y=(0, 21, 27)):
    v = (x[0] + Fraction(x[1], x[2])) * (y[0] + Fraction(y[1], y[2]))
    v = Fraction(v)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(x=(6, 9, 14), y=(0, 21, 27)):
    p = (x[0] * x[2] + x[1]) * (y[0] * y[2] + y[1])
    d = x[2] * y[2]
    g = max(k for k in range(1, d + 1) if p % k == 0 and d % k == 0)
    return (p // g, d // g) if d // g != 1 else p // g
