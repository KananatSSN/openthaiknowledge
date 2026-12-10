"""ข้อ 7 — g₁ + g₂ (ขอบเขตของ z) สำหรับทรงสี่หน้าในข้อ 6: 0 ≤ z ≤ h y, so g₁ + g₂ = h y = y (h = 1).

The answer is the coefficient h of y. ``check`` finds the z-extremes at a sample (x, y) by
barycentric membership and divides their sum by y.
"""

from ._tetra import inside

PARAMS = {"h": 1.0}
ANSWER = 1.0
VARIANTS = [{"h": 2.0}, {"h": 0.5}, {"h": 3.0}]
TOL = 1e-3


def solve(h=1.0):
    return h


def check(h=1.0):
    x, y, n = 0.8, 0.5, 4000
    zs = [h * k / n for k in range(n + 1) if inside(h, x, y, h * k / n)]
    return round((min(zs) + max(zs)) / y, 3)
