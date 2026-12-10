"""ข้อ 6 — 1¼ ÷ 1⅞ = 2/3; 2/3 + 2½ − 7/6 = 2; and 1¼ ÷ 2 = 0.625.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': (1, 1, 4), 'b': (1, 7, 8), 'c': (2, 1, 2), 'd': ((3, 1, 2), (0, 1, 3))}
ANSWER = 0.625
VARIANTS = [{'c': (3, 1, 2)}, {'a': (2, 1, 2)}, {'b': (2, 1, 2)}]
TOL = 1e-12


def solve(a=(1, 1, 4), b=(1, 7, 8), c=(2, 1, 2), d=((3, 1, 2), (0, 1, 3))):
    m = lambda t: t[0] + Fraction(t[1], t[2])
    v = m(a) / (m(a) / m(b) + m(c) - m(d[0]) * m(d[1]))
    return float(v)


def check(a=(1, 1, 4), b=(1, 7, 8), c=(2, 1, 2), d=((3, 1, 2), (0, 1, 3))):
    m = lambda t: t[0] + t[1] / t[2]
    return m(a) / (m(a) / m(b) + m(c) - m(d[0]) * m(d[1]))
