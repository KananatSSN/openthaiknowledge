"""ข้อ 6 — ∠TQP = 180° − 73° = 107° and ∠QTP = 60°, so the exterior angle QPU is 167°.

``check`` uses coordinates; r is the 73."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'r': 73}
ANSWER = 167
TOL = 1e-6
VARIANTS = [{'r': 80}]


def solve(r=73):
    return 180 - r + 60


def check(r=73):
    # T = (0, 0), S in the direction r above the horizontal, U 60° to the right of S; AB is the line y = 0.1
    s, u = radians(r), radians(r - 60)
    q = (0.1 * cos(s) / sin(s), 0.1)
    p = (0.1 * cos(u) / sin(u), 0.1)
    far = (p[0] + cos(u), p[1] + sin(u))
    a = abs(degrees(atan2(q[1] - p[1], q[0] - p[0]) - atan2(far[1] - p[1], far[0] - p[0])))
    return min(a, 360 - a)

