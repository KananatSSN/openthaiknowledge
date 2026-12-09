"""ข้อ 5 — x = (4/3)t³ + 1, y = t³ (0 ≤ t ≤ T, T = 3) หมุนรอบแกน x: ds = √(16t⁴ + 9t⁴)dt = 5t²dt, S = 2π∫₀ᵀ t³·5t²dt = (5π/3)T⁶ = 1215π.

The answer is 1215π. ``check`` sums the lateral areas of conical frusta over a fine partition.
"""

import math

PARAMS = {"T": 3.0}
ANSWER = 1215 * math.pi
VARIANTS = [{"T": 1.0}, {"T": 2.0}, {"T": 1.5}]
TOL = 1e-7


def solve(T=3.0):
    return 5 * math.pi * T ** 6 / 3


def check(T=3.0):
    n = 20000
    pts = [(4 / 3 * t ** 3 + 1, t ** 3) for t in (T * i / n for i in range(n + 1))]
    return sum(math.pi * (p[1] + q[1]) * math.dist(p, q) for p, q in zip(pts, pts[1:]))
