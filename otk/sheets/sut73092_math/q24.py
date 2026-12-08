"""ข้อ 24 — r₁ + r₂: the disc is 0 ≤ r ≤ R, so r₁ + r₂ = R = 3/2. ``check`` scans a ray for the disc."""

import math

PARAMS = {"R": 1.5, "c": 16.0}
ANSWER = 1.5
VARIANTS = [{"R": 2.0}, {"c": 10.0}, {"R": 1.0}]
TOL = 1e-4


def solve(R=1.5, c=16.0):
    return R


def check(R=1.5, c=16.0):
    n = 100000
    rs = [3 * R * k / n for k in range(n + 1)]
    inside = [r for r in rs if (r * math.cos(0.7)) ** 2 + (r * math.sin(0.7)) ** 2 <= R * R]
    return round(min(inside) + max(inside), 4)
