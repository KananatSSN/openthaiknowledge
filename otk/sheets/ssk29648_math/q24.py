"""ข้อ 1.24 — 3/4 + 3/4 − 9/8 = 3/8.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': (3, 4), 'b': ((5, 7), (20, 21)), 'c': ((3, 2), (3, 4))}
ANSWER = 0.375
VARIANTS = [{'a': (1, 4)}, {'c': ((5, 2), (3, 4))}, {'b': ((5, 7), (10, 21))}]
TOL = 1e-12


def solve(a=(3, 4), b=((5, 7), (20, 21)), c=((3, 2), (3, 4))):
    f = lambda t: Fraction(*t)
    return float(f(a) + f(b[0]) / f(b[1]) - f(c[0]) * f(c[1]))


def check(a=(3, 4), b=((5, 7), (20, 21)), c=((3, 2), (3, 4))):
    f = lambda t: t[0] / t[1]
    return f(a) + f(b[0]) / f(b[1]) - f(c[0]) * f(c[1])
