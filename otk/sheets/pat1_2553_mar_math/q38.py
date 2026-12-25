"""ข้อ 38 — f(x) = 2x√x + 5x − 2, f(16) = 206 and f(4) = 34: 204/34 = 6.

The stem says "for every real x", but √x needs x ≥ 0; only x near 4 matters. f(1) is ``f1``. ``check`` adds up f′ from 1."""
import math
from fractions import Fraction

PARAMS = {'f1': 5}
ANSWER = 6
TOL = 1e-5
VARIANTS = [{'f1': 7}, {'f1': 10}, {'f1': -3}]


def solve(f1):
    c = f1 - 7
    return Fraction(206 + c, 36 + c)


def check(f1):
    def f(x):
        n = 4000
        h = (x - 1) / n
        return f1 + h * math.fsum(3 * math.sqrt(1 + (k + 0.5) * h) + 5 for k in range(n))
    return (f(16) - 2) / f(4)
