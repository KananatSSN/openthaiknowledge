"""ข้อ 17 — 1½ × ⅓ = ½ and ½ − ¼ = ¼.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': (3, 2), 'b': (1, 3), 'c': (1, 4)}
ANSWER = 0.25
VARIANTS = [{'c': (1, 6)}, {'a': (5, 2)}, {'b': (2, 3)}]
TOL = 1e-12


def solve(a=(3, 2), b=(1, 3), c=(1, 4)):
    return float(Fraction(*a) * Fraction(*b) - Fraction(*c))


def check(a=(3, 2), b=(1, 3), c=(1, 4)):
    return a[0] / a[1] * b[0] / b[1] - c[0] / c[1]
