"""ข้อ 6 — the price falls from 2 to 1.25 baht a lime: 37.5% lower.

The answer is the percentage. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': (2, 1), 'b': (5, 4)}
ANSWER = 37.5
VARIANTS = [{'b': (6, 4)}, {'a': (3, 1)}, {'b': (7, 5)}]
TOL = 1e-9


def solve(a=(2, 1), b=(5, 4)):
    pa, pb = Fraction(*a), Fraction(*b)
    return float((pa - pb) * 100 / pa)


def check(a=(2, 1), b=(5, 4)):
    pa, pb = a[0] / a[1], b[0] / b[1]
    return round(100 - 100 * pb / pa, 9)
