"""ข้อ 79 — ∠C = 60° and BC = BD make △BCD equilateral, so AD = 8 and △ABD is half of △ABC: 16√3.

BC = s. ``check`` finds D on AC with coordinates."""
import math

PARAMS = {'s': 8}
ANSWER = 16 * math.sqrt(3)
VARIANTS = [{'s': 4}, {'s': 6}, {'s': 10}]


def solve(s=8):
    return s * s * math.sqrt(3) / 4


def check(s=8):
    ab = s / math.tan(math.radians(30))
    u = (-s, ab)                                 # from C = (s, 0) to A = (0, ab); B at the origin
    t = 2 * s * s / (u[0] ** 2 + u[1] ** 2)
    D = (s + t * u[0], t * u[1])
    assert math.isclose(math.hypot(*D), s)
    return ab * D[0] / 2
