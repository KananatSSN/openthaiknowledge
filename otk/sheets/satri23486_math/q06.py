"""ข้อ 6 — 1/6 − 3/4 + 25/36 = 1/9.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'p': ((3, 4), (2, 9)), 'q': ((1, 2), (3, 2)), 'r': ((5, 6), (6, 5))}
ANSWER = 1 / 9
VARIANTS = [{'r': ((5, 6), (5, 6))}, {'q': ((1, 2), (1, 2))}, {'p': ((3, 4), (4, 9))}]
TOL = 1e-12


def solve(p=((3, 4), (2, 9)), q=((1, 2), (3, 2)), r=((5, 6), (6, 5))):
    f = lambda t: Fraction(*t)
    return float(f(p[0]) * f(p[1]) - f(q[0]) * f(q[1]) + f(r[0]) / f(r[1]))


def check(p=((3, 4), (2, 9)), q=((1, 2), (3, 2)), r=((5, 6), (6, 5))):
    f = lambda t: t[0] / t[1]
    return f(p[0]) * f(p[1]) - f(q[0]) * f(q[1]) + f(r[0]) / f(r[1])
