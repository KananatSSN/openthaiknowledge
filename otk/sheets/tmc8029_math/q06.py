"""ข้อ 6 — ∠TQP = 180° − 64° = 116° and ∠QTP = 45°, so the exterior angle QPU is 161°.

``check`` uses coordinates; r is the 64."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'r': 64}
ANSWER = 161
TOL = 1e-6
VARIANTS = [{'r': 70}]


def solve(r=64):
    return 180 - r + 45


def check(r=64):
    # AB on the line y = 0 with Q(0, 0); T below, S above, U is S turned clockwise about T and √2 times as far
    c, s = cos(radians(r)), sin(radians(r))
    t, top = (-c, -s), (4 * c, 4 * s)
    v = (top[0] - t[0], top[1] - t[1])
    u = (t[0] + v[0] + v[1], t[1] + v[1] - v[0])
    k = -t[1] / (u[1] - t[1])
    px = t[0] + k * (u[0] - t[0])
    return 180 - abs(degrees(atan2(u[1], u[0] - px))) if px > 0 else None

