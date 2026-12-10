"""ข้อ 3 — savings of 4/9 of 27,000 baht: 4/9 × 27,000 = 12,000 (option 1). The answer is the value of that number sentence.

x and y are (whole, numerator, denominator). The answer is the product in lowest terms as (numerator, denominator), or a whole number. ``check`` multiplies the improper-fraction numerators and denominators in integers."""

from fractions import Fraction

PARAMS = {'x': (0, 4, 9), 'y': (27000, 0, 1)}
ANSWER = 12000
VARIANTS = [{'x': (0, 2, 9)}, {'y': (36000, 0, 1)}, {'x': (0, 3, 8), 'y': (24000, 0, 1)}]


def solve(x=(0, 4, 9), y=(27000, 0, 1)):
    v = (x[0] + Fraction(x[1], x[2])) * (y[0] + Fraction(y[1], y[2]))
    v = Fraction(v)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(x=(0, 4, 9), y=(27000, 0, 1)):
    p = (x[0] * x[2] + x[1]) * (y[0] * y[2] + y[1])
    d = x[2] * y[2]
    g = max(k for k in range(1, d + 1) if p % k == 0 and d % k == 0)
    return (p // g, d // g) if d // g != 1 else p // g
