"""ข้อ 6 — (15/8 ÷ 5/4) − 7/6 + 7/3 = 8/3, and 8/3 ÷ 5/3 = 1.6.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': ((1, 7, 8), (1, 1, 4)), 'b': ((3, 1, 2), (0, 1, 3)), 'c': (2, 1, 3), 'd': (1, 2, 3)}
ANSWER = 1.6
VARIANTS = [{'c': (3, 1, 3)}, {'d': (2, 2, 3)}, {'b': ((2, 1, 2), (0, 1, 3))}]
TOL = 1e-12


def solve(a=((1, 7, 8), (1, 1, 4)), b=((3, 1, 2), (0, 1, 3)), c=(2, 1, 3), d=(1, 2, 3)):
    m = lambda t: t[0] + Fraction(t[1], t[2])
    v = (m(a[0]) / m(a[1]) - m(b[0]) * m(b[1]) + m(c)) / m(d)
    return float(v)


def check(a=((1, 7, 8), (1, 1, 4)), b=((3, 1, 2), (0, 1, 3)), c=(2, 1, 3), d=(1, 2, 3)):
    m = lambda t: t[0] + t[1] / t[2]
    return (m(a[0]) / m(a[1]) - m(b[0]) * m(b[1]) + m(c)) / m(d)
