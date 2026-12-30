"""ข้อ 51 — f = −4, f′ = 14/4 and f″ = −28/8 at −2: −4 + 7/2 + 7/2 = 3.

``check`` uses difference quotients; p is the point."""
from fractions import Fraction

PARAMS = {'p': -2}
ANSWER = 3
VARIANTS = [{'p': -3}]
TOL = 1e-6


def solve(p=-2):
    t = p + 4
    return float(Fraction(3 * p - 2, t) + Fraction(14, t ** 2) + Fraction(28, t ** 3))


def check(p=-2):
    def f(x):
        return (3 * x - 2) / (x + 4)
    h = Fraction(1, 10 ** 5)
    p = Fraction(p)
    return float(f(p) + (f(p + h) - f(p - h)) / (2 * h) - (f(p + h) - 2 * f(p) + f(p - h)) / (h * h))
