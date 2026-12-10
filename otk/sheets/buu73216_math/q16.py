"""ข้อ 16 — (f⁻¹)′(y₀) for f = √(x + 1), x ≥ −1 (y₀ = 2): f(3) = 2, f′(3) = 1/(2·2) = 1/4, so (f⁻¹)′(2) = 4 (= 2y₀).

The answer is 2y₀. ``check`` inverts f by bisection and differences.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"y0": 2.0}
ANSWER = 4.0
VARIANTS = [{"y0": 1.0}, {"y0": 3.0}, {"y0": 0.5}]
TOL = 1e-6


def solve(y0=2.0):
    return 2 * y0


def check(y0=2.0):
    def inverse(y):
        lo, hi = -1.0, 1000.0
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if math.sqrt(mid + 1) < y else (lo, mid)
        return (lo + hi) / 2

    return deriv(inverse, y0, 1e-3)
