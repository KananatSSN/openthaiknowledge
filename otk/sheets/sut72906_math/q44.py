"""ข้อ 44 — ∂z/∂r ที่ (r, s) = (1, 1) สำหรับ z = 2xy³ + 3x²/y, x = r²s, y = s²/r: z_x·2rs − z_y s²/r² = 16 − 3 = 13.
``check`` composes and takes a central difference.
"""

from ._z43 import z, zx, zy

PARAMS = {"r": 1.0, "s": 1.0}
ANSWER = 13.0
VARIANTS = [{"r": 2.0}, {"s": 0.5}, {"r": 0.5, "s": 1.5}]
TOL = 1e-6


def solve(r=1.0, s=1.0):
    x, y = r * r * s, s * s / r
    return zx(x, y) * 2 * r * s + zy(x, y) * -s * s / (r * r)


def check(r=1.0, s=1.0):
    def g(r, s):
        return z(r * r * s, s * s / r)

    h = 1e-5
    return (g(r + h, s) - g(r - h, s)) / (2 * h)
