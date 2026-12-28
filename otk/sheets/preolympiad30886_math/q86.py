"""ข้อ 86 — 90° − 60° = 30°.

``base`` is the base angle of the isosceles triangle CDE (60° when equilateral). ``check`` measures."""
import math

PARAMS = {'base': 60}
ANSWER = 30
VARIANTS = [{'base': 45}, {'base': 50}, {'base': 25}]


def solve(base=60):
    return 90 - base


def check(base=60):
    E = (0.5, 0.5 * math.tan(math.radians(base)))    # D at the origin, C = (1, 0), A = (0, 1)
    return math.degrees(math.acos(E[1] / math.hypot(*E)))
