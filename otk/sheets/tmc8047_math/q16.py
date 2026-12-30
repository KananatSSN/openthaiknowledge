"""ข้อ 16 — BD = BO = OD, so ∠OBD = 60°; in OBDC the angles at O and D are 100°, so ∠OCD = 100° and ∠ACD = 80°.

``check`` finds the points with coordinates; centre is the angle at O."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'centre': 100}
ANSWER = 80
TOL = 1e-6
VARIANTS = [{'centre': 110}]


def solve(centre=100):
    return 180 - (360 - 60 - 2 * centre)


def check(centre=100):
    # O(0, 0), B(1, 0), A at the angle centre; D on the arc with BD = 1, C on OA with CD = CO
    t = radians(centre)
    lo, hi = 0.0, t
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 2 * sin(m / 2) < 1 else (lo, m)
    dx, dy = cos(lo), sin(lo)
    c = 1 / (2 * (dx * cos(t) + dy * sin(t)))
    cx, cy = c * cos(t), c * sin(t)
    a = atan2(sin(t) - cy, cos(t) - cx) - atan2(dy - cy, dx - cx)
    return degrees(a) % 360

