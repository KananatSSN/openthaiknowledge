"""ข้อ 16 — (f⁻¹)′(1) for f = c/(x² − 1), x > 0 (c = 3): f(x) = 1 at x = √(c + 1) = 2, f′(2) = −2cx/(x² − 1)² = −4/3, so
(f⁻¹)′(1) = 1/f′(2) = −3/4.

The answer is −3/4. ``check`` inverts f by bisection and differences f⁻¹ at 1.
"""

import math

from ._num import deriv

PARAMS = {"c": 3.0}
ANSWER = -0.75
VARIANTS = [{"c": 8.0}, {"c": 1.0}, {"c": 15.0}]
TOL = 1e-7


def solve(c=3.0):
    x = math.sqrt(c + 1)
    return (x * x - 1) ** 2 / (-2 * c * x)


def check(c=3.0):
    def inverse(y):
        lo, hi = 1.0 + 1e-9, 100.0          # f decreases from +∞ to 0 on (1, ∞)
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if c / (mid * mid - 1) > y else (lo, mid)
        return (lo + hi) / 2

    return deriv(inverse, 1.0, 1e-3)
