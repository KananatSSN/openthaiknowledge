"""ข้อ 11 — With the dotted line through E the inner angles at E are 3x and 180° − 60° = 120°, and the outer one is 3x: 6x + 120° = 360°, so 3x = 120°.

``check`` turns the ray EB until the angles agree; c is the 60."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'c': 60}
ANSWER = 120
TOL = 1e-06
VARIANTS = [{'c': 50}]


def solve(c=60):
    return (360 - (180 - c)) / 2


def check(c=60):
    lo, hi = 90.0, 179.0
    for _ in range(200):
        a = (lo + hi) / 2                                       # ∠BAD; AD and BE point down at the angle a from AB
        eb = (cos(radians(180 - a)), sin(radians(180 - a)))     # from E up to B
        ec = (cos(radians(180 - c)) * -1, -sin(radians(180 - c)))
        out = (degrees(atan2(eb[1], eb[0])) - degrees(atan2(ec[1], ec[0]))) % 360
        lo, hi = (lo, a) if out < a else (a, hi)
    return a

