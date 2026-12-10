"""ข้อ 43 — dz/dt ที่ t₀ = 0 สำหรับ z = 2xy³ + 3x²/y, x = sin t, y = cos 2t: z_x cos t − 2 z_y sin 2t = 2.
``check`` composes and takes a central difference.
"""

import math

from ._z43 import z, zx, zy

PARAMS = {"t0": 0.0}
ANSWER = 2.0
VARIANTS = [{"t0": 0.3}, {"t0": -0.2}, {"t0": 0.6}]
TOL = 1e-7


def solve(t0=0.0):
    x, y = math.sin(t0), math.cos(2 * t0)
    return zx(x, y) * math.cos(t0) + zy(x, y) * -2 * math.sin(2 * t0)


def check(t0=0.0):
    h = 1e-5
    return (z(math.sin(t0 + h), math.cos(2 * t0 + 2 * h)) - z(math.sin(t0 - h), math.cos(2 * t0 - 2 * h))) / (2 * h)
