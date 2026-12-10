"""ข้อ 37 — z = x²y², x = u cos v, y = u sin v ที่ (u, v) = (1, π/4): z = u⁴cos²v sin²v, ∂z/∂u = 4u³cos²v sin²v = 1.

``check`` composes the functions and takes a central difference.
"""

import math

PARAMS = {"u": 1.0, "v": math.pi / 4}
ANSWER = 1.0
VARIANTS = [{"u": 2.0}, {"v": math.pi / 6}, {"u": 0.5, "v": 1.0}]
TOL = 1e-7


def solve(u=1.0, v=math.pi / 4):
    return 4 * u ** 3 * (math.cos(v) * math.sin(v)) ** 2


def check(u=1.0, v=math.pi / 4):
    def z(u, v):
        x, y = u * math.cos(v), u * math.sin(v)
        return x * x * y * y

    h = 1e-5
    return round((z(u + h, v) - z(u - h, v)) / (2 * h), 9)
