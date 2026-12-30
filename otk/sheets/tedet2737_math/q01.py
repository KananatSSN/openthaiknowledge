"""ข้อ 1 — The inner values are 0.75 and 1, so 0.75 · 0.6 = 9/20.

``check`` multiplies out with whole numbers; m is ten times the 1.6."""
from fractions import Fraction

PARAMS = {'m': 16}
ANSWER = 29
VARIANTS = [{'m': 18}]


def solve(m=16):
    f = lambda a, b, c: a * (b - c)
    x = f(f(Fraction(1, 2), 4, Fraction(5, 2)), Fraction(m, 10), f(Fraction(12, 5), Fraction(2, 3), Fraction(1, 4)))
    return x.numerator + x.denominator


def check(m=16):
    # 0.75 = 75/100 and the last value is 2.4 · 8/12 − 2.4 · 3/12 = 1
    top, low = 75 * (m - 10), 1000
    return next((top + low) // g for g in range(low, 0, -1) if top % g == 0 and low % g == 0)

