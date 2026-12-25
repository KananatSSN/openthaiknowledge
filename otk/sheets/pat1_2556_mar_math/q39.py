"""ข้อ 39 — b = f″(0) = 6 and a = 12: f = 3x⁴ + 3x² + C. f(2) = f(1) + f(0): 60 + C = 6 + 2C, C = 54. g′(−1) = 5·f(−1) + (−3)·f′(−1) =
5·60 + 54 = 354.

f′(1) = ``one`` and f″(0) = ``b``. ``check`` builds f and differentiates g numerically."""
from fractions import Fraction

PARAMS = {'one': 18, 'b': 6}
ANSWER = 354
TOL = 1e-6
VARIANTS = [{'one': 10}, {'b': 2}, {'one': -2, 'b': 6}]


def solve(one, b):
    a = one - b
    F = lambda x: Fraction(a * x ** 4, 4) + Fraction(b * x * x, 2)
    C = F(2) - F(1)
    return 5 * (F(1) + C) + 3 * one


def check(one, b):
    slope = lambda x: (one - b) * x ** 3 + b * x
    simpson = lambda u, v: Fraction(v - u, 6) * (slope(u) + 4 * slope(Fraction(u + v, 2)) + slope(v))
    f0 = simpson(1, 2)                                   # f(2) − f(1) = f(0)
    f = lambda x: f0 + simpson(0, x)                     # exact for a cubic
    g = lambda x: (x ** 3 + 2 * x) * f(x)
    h = Fraction(1, 10 ** 5)
    return (g(-1 + h) - g(-1 - h)) / (2 * h)
