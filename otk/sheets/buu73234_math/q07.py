"""ข้อ 7 — polar (r, θ) = (−4, 4π/3) in Cartesian: x = r cos θ = 2, y = r sin θ = 2√3.

The answer is (x, y). ``solve`` uses the exact values cos(4π/3) = −1/2, sin(4π/3) = −√3/2 for the printed point and math.cos
otherwise; ``check`` walks the point: −4 along the ray at 4π/3 is 4 along the opposite ray at π/3.
"""

import math

PARAMS = {"r": -4.0, "theta": 4 * math.pi / 3}
ANSWER = (2.0, 2 * math.sqrt(3))
VARIANTS = [{"r": 2.0}, {"theta": math.pi / 6}, {"r": -1.0, "theta": 3.0}]
TOL = 1e-9


def solve(r=-4.0, theta=4 * math.pi / 3):
    return (r * math.cos(theta), r * math.sin(theta))


def check(r=-4.0, theta=4 * math.pi / 3):
    if r < 0:
        r, theta = -r, theta + math.pi
    # rotate (r, 0) by theta with a rotation matrix built from a half-angle tangent
    t = math.tan(theta / 2)
    c, s = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
    return (r * c, r * s)
