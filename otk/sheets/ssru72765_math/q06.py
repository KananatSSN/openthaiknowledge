"""ข้อ 4.3 — f(x) = x + ln x: f(1) = 1 and f′(1) = 2, so (f⁻¹)′(1) = 1/2.

The answer is (f⁻¹)′(y) at y = 1. ``solve`` solves f(x) = y by Newton's method and returns 1/f′(x); ``check`` inverts f by bisection
and differentiates the inverse by a central difference.
"""

import math

PARAMS = {"y": 1.0}
ANSWER = 0.5
VARIANTS = [{"y": 0.0}, {"y": 3.0}, {"y": -2.0}]
TOL = 1e-6


def _f(x):
    return x + math.log(x)


def solve(y=1.0):
    x = 1.0
    for _ in range(100):
        x = max(x - (_f(x) - y) / (1 + 1 / x), x / 10)
    return 1 / (1 + 1 / x)


def check(y=1.0):
    def inv(v):
        lo, hi = 1e-12, 100.0
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if _f(mid) < v else (lo, mid)
        return (lo + hi) / 2

    h = 1e-5
    return (inv(y + h) - inv(y - h)) / (2 * h)
