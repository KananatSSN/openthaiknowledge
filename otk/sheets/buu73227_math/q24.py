"""ข้อ 24 — (f⁻¹)′(y₀) for f = x²/(x + 3), x < 0 (y₀ = 4): x² = 4x + 12 gives x = −2 (x < 0); f′ = (x² + 6x)/(x + 3)², f′(−2) = −8,
so (f⁻¹)′(4) = −1/8.

The answer is −1/8. ``check`` inverts f on (−3, 0) by bisection and differences.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"y0": 4.0}
ANSWER = -0.125
VARIANTS = [{"y0": 1.0}, {"y0": 9.0}, {"y0": 0.5}]
TOL = 1e-6


def solve(y0=4.0):
    x = (y0 - math.sqrt(y0 * y0 + 12 * y0)) / 2      # the root of x² − y₀x − 3y₀ = 0 with x < 0
    return (x + 3) ** 2 / (x * x + 6 * x)


def check(y0=4.0):
    def inverse(y):
        lo, hi = -3 + 1e-12, -1e-12                  # f decreases from +∞ to 0 on (−3, 0)
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if mid * mid / (mid + 3) > y else (lo, mid)
        return (lo + hi) / 2

    return deriv(inverse, y0, 1e-3)
