"""ข้อ 13 — 1 − 2x² + 2 = 4(1 − x²) gives x² = ½.

``check`` finds the two solutions by halving."""
from math import acos, asin, cos, sin

PARAMS = {'c': 2}
ANSWER = -0.5
VARIANTS = [{'c': 1.5}, {'c': 2.5}]


def solve(c=2):
    return -(3 - c) / 2


def check(c=2):
    def f(x):
        return cos(2 * asin(x)) + c - 4 * sin(acos(x)) ** 2
    out = 1
    for far in (-1.0, 1.0):
        a, b = 0.0, far
        assert f(a) < 0 < f(b)
        for _ in range(200):
            m = (a + b) / 2
            a, b = (m, b) if f(m) < 0 else (a, m)
        out *= a
    return out
