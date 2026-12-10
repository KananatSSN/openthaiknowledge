"""ข้อ 11 — 2½ ÷ 1 17/18 × 21/25 = 9/7 × 21/25 = 27/25, plus 3 1/10 is 209/50 = 4 9/50.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': (31, 10), 'b': (5, 2), 'c': (35, 18), 'd': (21, 25)}
ANSWER = 4.18
VARIANTS = [{'a': (3, 1)}, {'d': (7, 25)}, {'b': (7, 2)}]
TOL = 1e-9


def solve(a=(31, 10), b=(5, 2), c=(35, 18), d=(21, 25)):
    return float(Fraction(*a) + Fraction(*b) / Fraction(*c) * Fraction(*d))


def check(a=(31, 10), b=(5, 2), c=(35, 18), d=(21, 25)):
    return a[0] / a[1] + b[0] / b[1] / (c[0] / c[1]) * d[0] / d[1]
