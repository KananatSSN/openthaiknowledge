"""ข้อ 18 — 7½ + 2⅗ = 10.1, 2 1/7 × 1 1/90 = 13/6, and 10.1 − 13/6 = 119/15 = 7 14/15: the quotient is 1.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': (7, 1, 2), 'b': (2, 3, 5), 'c': (2, 1, 7), 'd': (1, 1, 90), 'e': (7, 14, 15)}
ANSWER = 1
VARIANTS = [{'e': (3, 29, 30)}, {'a': (8, 1, 2)}, {'d': (2, 1, 90)}]


def solve(a=(7, 1, 2), b=(2, 3, 5), c=(2, 1, 7), d=(1, 1, 90), e=(7, 14, 15)):
    m = lambda t: t[0] + Fraction(t[1], t[2])
    v = (m(a) + m(b) - m(c) * m(d)) / m(e)
    return int(v) if v.denominator == 1 else float(v)


def check(a=(7, 1, 2), b=(2, 3, 5), c=(2, 1, 7), d=(1, 1, 90), e=(7, 14, 15)):
    m = lambda t: t[0] + t[1] / t[2]
    v = (m(a) + m(b) - m(c) * m(d)) / m(e)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
