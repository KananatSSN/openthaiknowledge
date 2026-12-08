"""ข้อ 22 — มุม θ ∈ [0, 2π) ของจุด (x, y) = (−√3, −1): 7π/6.

``solve`` uses atan2; ``check`` uses arccos(x/r) and flips it below the x-axis.
"""

import math

PARAMS = {"x": -math.sqrt(3), "y": -1.0}
ANSWER = 7 * math.pi / 6
VARIANTS = [{"y": 1.0}, {"x": 1.0}, {"x": 0.5, "y": -2.0}]
TOL = 1e-9


def solve(x=-math.sqrt(3), y=-1.0):
    return math.atan2(y, x) % (2 * math.pi)


def check(x=-math.sqrt(3), y=-1.0):
    t = math.acos(x / math.hypot(x, y))
    return t if y >= 0 else 2 * math.pi - t
