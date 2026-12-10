"""ข้อ 8 — polar (−4, −π/4) to Cartesian: x = −4cos(−π/4) = −2√2, y = −4sin(−π/4) = 2√2.

The answer is (x, y). ``check`` flips the negative radius to the opposite ray and rotates with half-angle tangents.
"""

import math

PARAMS = {"r": -4.0, "theta": -math.pi / 4}
ANSWER = (-2 * math.sqrt(2), 2 * math.sqrt(2))
VARIANTS = [{"r": 2.0}, {"theta": math.pi / 3}, {"r": -1.0, "theta": 2.5}]
TOL = 1e-9


def solve(r=-4.0, theta=-math.pi / 4):
    return (r * math.cos(theta), r * math.sin(theta))


def check(r=-4.0, theta=-math.pi / 4):
    if r < 0:
        r, theta = -r, theta + math.pi
    t = math.tan(theta / 2)
    return (r * (1 - t * t) / (1 + t * t), r * 2 * t / (1 + t * t))
