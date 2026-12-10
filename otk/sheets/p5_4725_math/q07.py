"""ข้อ 7 — sold at 8/9 of 990 baht, the discount is 990 × (1 − 8/9) = 110 baht (option 3). The answer is the value of that number sentence. It is entered as x = 990, y = 1 − 8/9 = 1/9.

x and y are (whole, numerator, denominator). The answer is the product in lowest terms as (numerator, denominator), or a whole number. ``check`` multiplies the improper-fraction numerators and denominators in integers."""

from fractions import Fraction

PARAMS = {'x': (990, 0, 1), 'y': (0, 1, 9)}
ANSWER = 110
VARIANTS = [{'x': (1260, 0, 1)}, {'y': (0, 2, 9)}, {'x': (840, 0, 1), 'y': (0, 1, 4)}]


def solve(x=(990, 0, 1), y=(0, 1, 9)):
    v = (x[0] + Fraction(x[1], x[2])) * (y[0] + Fraction(y[1], y[2]))
    v = Fraction(v)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(x=(990, 0, 1), y=(0, 1, 9)):
    p = (x[0] * x[2] + x[1]) * (y[0] * y[2] + y[1])
    d = x[2] * y[2]
    g = max(k for k in range(1, d + 1) if p % k == 0 and d % k == 0)
    return (p // g, d // g) if d // g != 1 else p // g
