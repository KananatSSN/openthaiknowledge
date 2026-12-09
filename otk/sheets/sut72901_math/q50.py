"""ข้อ 50 — dz/dt ที่ t₀ = 0 สำหรับ z = 2x³y + 3xy², x = cos t, y = sin t: z_x·(−sin t) + z_y·cos t = 2.

``check`` composes and takes a central difference.
"""

import math

from ._z50 import z, zx, zy

PARAMS = {"t0": 0.0}
ANSWER = 2.0
VARIANTS = [{"t0": 0.5}, {"t0": math.pi / 4}, {"t0": 2.0}]
TOL = 1e-7


def solve(t0=0.0):
    x, y = math.cos(t0), math.sin(t0)
    return zx(x, y) * -math.sin(t0) + zy(x, y) * math.cos(t0)


def check(t0=0.0):
    h = 1e-5
    return (z(math.cos(t0 + h), math.sin(t0 + h)) - z(math.cos(t0 - h), math.sin(t0 - h))) / (2 * h)
