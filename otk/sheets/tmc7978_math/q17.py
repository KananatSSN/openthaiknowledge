"""ข้อ 17 — ∠ACB = 106°/2 = 53° and ∠BCD = 180° − 106° = 74°, so ∠ACD = 21°.

``check`` puts the points on the circle; a is the 106."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'a': 106}
ANSWER = 21
TOL = 1e-6
VARIANTS = [{'a': 110}]


def solve(a=106):
    return 180 - a - a / 2


def check(a=106):
    def at(t):
        return (cos(radians(t)), sin(radians(t)))

    def angle(p, q, r):
        d = abs(degrees(atan2(p[1] - q[1], p[0] - q[0]) - atan2(r[1] - q[1], r[0] - q[0])))
        return min(d, 360 - d)
    p, b = at(0), at(a)
    lo, hi = a + 1.0, 359.0
    for _ in range(100):                                    # move D until ∠DAB is right
        t = (lo + hi) / 2
        lo, hi = (t, hi) if angle(at(t), p, b) < a else (lo, t)
    return angle(p, at((a + lo) / 2), at(lo))

