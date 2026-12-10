"""ข้อ 9 — f = x³ + 3x² − 45x + 7: f′ = 3(x² + 2x − 15) = 3(x + 5)(x − 3), so the positive critical point is c = 3.

The answer is c. ``check`` scans f′ (numeric) for a sign change on (0, 100) and bisects.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 45.0}
ANSWER = 3.0
VARIANTS = [{"k": 9.0}, {"k": 24.0}, {"k": 105.0}]
TOL = 1e-6


def solve(k=45.0):
    return -1 + math.sqrt(1 + k / 3)              # x² + 2x − k/3 = 0


def check(k=45.0):
    def fp(x):
        return deriv(lambda t: t ** 3 + 3 * t * t - k * t + 7, x)

    lo, hi = 1e-9, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if fp(mid) < 0 else (lo, mid)
    return (lo + hi) / 2
