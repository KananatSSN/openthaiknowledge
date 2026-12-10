"""ข้อ 1.2 — 69/2 ÷ 3/8 = 92 and 5/4 + 2/3 = 23/12, so the quotient is 48.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': (69, 2), 'b': (3, 8), 'c': (5, 4), 'd': (2, 3)}
ANSWER = 48
VARIANTS = [{'a': (23, 2)}, {'c': (1, 4)}, {'b': (3, 4)}]


def solve(a=(69, 2), b=(3, 8), c=(5, 4), d=(2, 3)):
    f = lambda t: Fraction(*t)
    v = f(a) / f(b) / (f(c) + f(d))
    return int(v) if v.denominator == 1 else float(v)


def check(a=(69, 2), b=(3, 8), c=(5, 4), d=(2, 3)):
    v = (a[0] / a[1]) / (b[0] / b[1]) / (c[0] / c[1] + d[0] / d[1])
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
