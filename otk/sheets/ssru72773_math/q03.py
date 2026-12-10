"""ข้อ 3 — f(x) = 1/(x + cos x) on [−1/2, 1/2]: f(0) = 1 and f′(x) = −(1 − sin x)/(x + cos x)², f′(0) = −1, so (f⁻¹)′(1) = −1.

The answer is (f⁻¹)′(y) at y = 1. ``solve`` solves f(x) = y by Newton's method (kept in [−1/2, 1/2]) and returns 1/f′(x); ``check`` inverts f (decreasing) by
bisection on [−1/2, 1/2] and differentiates the inverse by a central difference.
"""

import math

PARAMS = {"y": 1.0}
ANSWER = -1.0
VARIANTS = [{"y": 0.9}, {"y": 1.2}, {"y": 2.0}]
TOL = 1e-6


def _f(x):
    return 1 / (x + math.cos(x))


def _df(x):
    return -(1 - math.sin(x)) / (x + math.cos(x)) ** 2


def solve(y=1.0):
    x = 0.0
    for _ in range(100):
        x = min(0.5, max(-0.5, x - (_f(x) - y) / _df(x)))
    return 1 / _df(x)


def check(y=1.0):
    def inv(v):
        lo, hi = -0.5, 0.5
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if _f(mid) > v else (lo, mid)
        return (lo + hi) / 2

    h = 1e-6
    return (inv(y + h) - inv(y - h)) / (2 * h)
