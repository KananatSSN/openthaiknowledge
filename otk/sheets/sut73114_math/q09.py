"""ข้อ 9 — θ₁, θ₂: k sin θ ≥ R gives arcsin(R/k) ≤ θ ≤ π − arcsin(R/k): (π/6, 5π/6) (k = 8, R = 4).

``check`` bisects k sin θ − R on each side of π/2.
"""

import math

PARAMS = {"k": 8.0, "R": 4.0}
ANSWER = (math.pi / 6, 5 * math.pi / 6)
VARIANTS = [{"k": 10.0}, {"R": 2.0}, {"k": 6.0, "R": 3 * math.sqrt(2)}]
TOL = 1e-9


def solve(k=8.0, R=4.0):
    t = math.asin(R / k)
    return (t, math.pi - t)


def check(k=8.0, R=4.0):
    def g(t):
        return k * math.sin(t) - R

    out = []
    for lo, hi in ((0.0, math.pi / 2), (math.pi / 2, math.pi)):
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
        out.append((lo + hi) / 2)
    return tuple(out)
