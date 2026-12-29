"""ข้อ 16 — with |u|² = 2 the two conditions give u · v = −1/2 and |v|² = 5/4.

``check`` puts u on an axis and solves for v by scanning."""
from math import hypot, sqrt

PARAMS = {'n': 2, 'k': 2}                       # |u|², and u + v ⊥ u − kv
ANSWER = -0.31622776601683794
VARIANTS = [{'k': 3}, {'k': 4}]


def solve(n=2, k=2):
    # n − (k − 1)d − kw = 0 and 2n + 3d − 2w = 0, d = u · v, w = |v|²
    d = (2 * n / k - 2 * n) / (3 + 2 * (k - 1) / k)
    w = (2 * n + 3 * d) / 2
    return d / sqrt(n * w)


def check(n=2, k=2):
    a = sqrt(n)
    # v = (x, y): the second condition gives y² from x; halve on x for the first
    lo, hi = -a / 2, 0.0

    def y2(x):
        return (2 * n + 3 * a * x) / 2 - x * x

    def f(x):
        return n - (k - 1) * a * x - k * (x * x + y2(x))
    assert f(lo) > 0 > f(hi)
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if f(x) > 0 else (lo, x)
    return lo / hypot(lo, sqrt(y2(lo)))
