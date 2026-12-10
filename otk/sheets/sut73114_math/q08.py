"""ข้อ 8 — g₁(θ) = R และ g₂(θ) = k sin θ (r between the circle r = 4 and r = 8 sin θ).

The answer is (R, k) = (4, 8). ``check`` finds, at sample angles, the radius where each circle is
crossed (bisection) and reads R and k off them.
"""

import math

PARAMS = {"k": 8.0, "R2": 16.0}
ANSWER = (4.0, 8.0)
VARIANTS = [{"k": 10.0}, {"R2": 9.0}, {"k": 6.0, "R2": 4.0}]
TOL = 1e-9


def solve(k=8.0, R2=16.0):
    return (math.sqrt(R2), k)


def _cross(f, hi):
    lo = 0.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return (lo + hi) / 2


def check(k=8.0, R2=16.0):
    t = 1.2
    c, s = math.cos(t), math.sin(t)
    inner = _cross(lambda r: r * r - R2, 10 * k)
    outer = _cross(lambda r: (r * c) ** 2 + (r * s) ** 2 - k * r * s if r > 1e-12 else -1.0, 10 * k)
    return (inner, outer / s)
