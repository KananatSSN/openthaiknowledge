"""ข้อ 2 — 2x√(1 − x²) = x gives x² = 3/4, so ab = −3/4 and the sine of its arctan is 3/5 in size.

``check`` finds both roots by halving."""
from math import asin, atan, sin, sqrt

PARAMS = {'k': 1}                       # sin(2 arcsin x) = kx
ANSWER = 0.6
VARIANTS = [{'k': 0.5}, {'k': 1.5}]


def solve(k=1):
    p = 1 - k * k / 4
    return p / sqrt(1 + p * p)


def check(k=1):
    def root(lo, hi):
        def f(x):
            return sin(2 * asin(x)) - k * x
        for _ in range(100):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if f(lo) * f(x) > 0 else (lo, x)
        return lo
    return abs(sin(atan(root(0.05, 1.0) * root(-1.0, -0.05))))
