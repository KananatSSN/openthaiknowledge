"""ข้อ 43 — z = (x + y)², x = tan⁻¹(uv), y = cos(u/v) ที่ (u, v) = (0, 1): ∂z/∂v = 2(x + y)(u/(1 + u²v²) + sin(u/v)·u/v²) = 0.

``check`` composes the functions and takes a central difference.
"""

import math

PARAMS = {"u0": 0.0, "v0": 1.0}
ANSWER = 0.0
VARIANTS = [{"u0": 1.0}, {"v0": 2.0}, {"u0": 0.5, "v0": 0.7}]
TOL = 1e-7


def solve(u0=0.0, v0=1.0):
    u, v = u0, v0
    x, y = math.atan(u * v), math.cos(u / v)
    return 2 * (x + y) * (u / (1 + (u * v) ** 2) + math.sin(u / v) * u / v ** 2)


def check(u0=0.0, v0=1.0):
    def z(u, v):
        return (math.atan(u * v) + math.cos(u / v)) ** 2

    h = 1e-5
    return round((z(u0, v0 + h) - z(u0, v0 - h)) / (2 * h), 9)
