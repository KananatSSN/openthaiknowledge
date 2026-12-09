"""ข้อ 51 — ∂z/∂r ที่ (r, s) = (1, 0) สำหรับ z = 2x³y + 3xy², x = r eˢ, y = s eʳ: z_x eˢ + z_y s eʳ = 0.

``check`` composes and takes a central difference.
"""

import math

from ._z50 import z, zx, zy

PARAMS = {"r": 1.0, "s": 0.0}
ANSWER = 0.0
VARIANTS = [{"r": 2.0}, {"s": 0.5}, {"r": 0.5, "s": -1.0}]
TOL = 1e-6


def solve(r=1.0, s=0.0):
    x, y = r * math.exp(s), s * math.exp(r)
    return zx(x, y) * math.exp(s) + zy(x, y) * s * math.exp(r)


def check(r=1.0, s=0.0):
    def g(r, s):
        return z(r * math.exp(s), s * math.exp(r))

    h = 1e-5
    return round((g(r + h, s) - g(r - h, s)) / (2 * h), 9)
