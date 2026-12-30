"""ข้อ 16 — Arc AD = 46° and arc BCD = 216° leave 98° for arc AB, so ∠OAB = (180° − 98°)/2 = 41°.

``check`` puts the points on the circle; dab is the 108°."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'dab': 108}
ANSWER = 41
TOL = 1e-6
VARIANTS = [{'dab': 100}]


def solve(dab=108):
    return (180 - (360 - 46 - 2 * dab)) / 2


def check(dab=108):
    def angle(p, q, r):
        d = abs(atan2(p[1] - q[1], p[0] - q[0]) - atan2(r[1] - q[1], r[0] - q[0]))
        return min(degrees(d), 360 - degrees(d))
    def at(t):
        return (cos(radians(t)), sin(radians(t)))
    a, d = at(0), at(-46)                                   # ∠ACD = 23° stands on the arc AD
    lo, hi = 1.0, 313.0
    for _ in range(100):                                    # move B until ∠DAB is right
        t = (lo + hi) / 2
        lo, hi = (t, hi) if angle(d, a, at(t)) > dab else (lo, t)
    return angle((0, 0), a, at(lo))

