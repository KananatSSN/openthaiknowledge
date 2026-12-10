"""ข้อ 45 — ∂z/∂s ที่ (r, s) = (1, 1) สำหรับ z = 2xy³ + 3x²/y, x = r²s, y = s²/r: z_x r² + z_y·2s/r = 8 + 6 = 14.
``check`` composes and takes a central difference.
"""

from ._z43 import z, zx, zy

PARAMS = {"r": 1.0, "s": 1.0}
ANSWER = 14.0
VARIANTS = [{"r": 2.0}, {"s": 0.5}, {"r": 0.5, "s": 1.5}]
TOL = 1e-6


def solve(r=1.0, s=1.0):
    x, y = r * r * s, s * s / r
    return zx(x, y) * r * r + zy(x, y) * 2 * s / r


def check(r=1.0, s=1.0):
    def g(r, s):
        return z(r * r * s, s * s / r)

    h = 1e-5
    return (g(r, s + h) - g(r, s - h)) / (2 * h)
