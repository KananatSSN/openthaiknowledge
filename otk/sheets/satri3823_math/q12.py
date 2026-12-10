"""ข้อ 12 — a = 0.00032/16 = 0.00002, b² = 0.2916/0.81 = 0.36 so b = 0.6, c = 0.6 − 0.2 = 0.4 and c² = 0.16.

The answer is c². ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'x': (4, 1000), 'y': (8, 100), 'd': 16, 'e': (54, 100), 'f': (81, 100)}
ANSWER = 0.16
VARIANTS = [{'d': 32}, {'e': (72, 100)}, {'x': (8, 1000)}]
TOL = 1e-9


def solve(x=(4, 1000), y=(8, 100), d=16, e=(54, 100), f=(81, 100)):
    import math
    a = Fraction(*x) * Fraction(*y) / d
    b2 = Fraction(*e) ** 2 / Fraction(*f)
    b = Fraction(math.isqrt(b2.numerator), math.isqrt(b2.denominator))
    assert b * b == b2
    c = b - 10000 * a
    return float(c * c)


def check(x=(4, 1000), y=(8, 100), d=16, e=(54, 100), f=(81, 100)):
    a = (x[0] / x[1]) * (y[0] / y[1]) / d
    b = ((e[0] / e[1]) ** 2 / (f[0] / f[1])) ** 0.5
    c = b - 10000 * a
    return round(c * c, 12)
