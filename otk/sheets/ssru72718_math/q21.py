"""ข้อ 21 — the curve x ln y + 9 = 5x − xy² + sec(πx) through (2, 1): differentiating, ln y + xy′/y = 5 − y² − 2xyy′ + π sec πx tan πx;
at (2, 1): 2y′ = 4 − 4y′, y′ = 2/3, and the tangent is y = (2/3)x − 1/3.

The answer is (slope, intercept). ``check`` solves the curve for y near 1 at x = 2 ± h (bisection) and takes the symmetric
difference quotient (one Richardson step).
"""

import math

PARAMS = {"c": 5.0}
ANSWER = (2 / 3, -1 / 3)
VARIANTS = [{"c": 7.0}, {"c": 6.0}, {"c": 8.0}]
TOL = 1e-6


def solve(c=5.0):
    """With cx in place of 5x the constant 9 becomes 2c − 1 so the curve still passes through (2, 1)."""
    slope = (c - 1) / 6                                       # 2y′ = (c − 1) − 4y′
    return (slope, 1 - 2 * slope)


def check(c=5.0):
    k = 2 * c - 1                                             # the constant that keeps (2, 1) on the curve (9 for c = 5)

    def F(x, y):
        return x * math.log(y) + k - (c * x - x * y * y + 1 / math.cos(math.pi * x))

    def y_at(x):
        lo, hi = 0.5, 1.5
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if (F(x, mid) < 0) == (F(x, lo) < 0) else (lo, mid)
        return (lo + hi) / 2

    def quotient(h):
        return (y_at(2 + h) - y_at(2 - h)) / (2 * h)

    slope = (4 * quotient(1e-3) - quotient(2e-3)) / 3
    return (slope, y_at(2.0) - 2 * slope)
