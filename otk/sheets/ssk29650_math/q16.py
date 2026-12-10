"""ข้อ 1.16 — (3/2)(15/4) ÷ (9/2) = 45/8 × 2/9 = 5/4 = 1¼.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': (1, 1, 2), 'b': (3, 3, 4), 'c': 6, 'd': (1, 1, 2)}
ANSWER = 1.25
VARIANTS = [{'c': 8}, {'b': (2, 1, 4)}, {'a': (2, 1, 2)}]
TOL = 1e-12


def solve(a=(1, 1, 2), b=(3, 3, 4), c=6, d=(1, 1, 2)):
    m = lambda t: t[0] + Fraction(t[1], t[2])
    return float(m(a) * m(b) / (c - m(d)))


def check(a=(1, 1, 2), b=(3, 3, 4), c=6, d=(1, 1, 2)):
    m = lambda t: t[0] + t[1] / t[2]
    return m(a) * m(b) / (c - m(d))
