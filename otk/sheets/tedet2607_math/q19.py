"""ข้อ 19 — ∠OCB = 20° and O beyond BC give ∠A = 110°, so ∠B = 25°.

``check`` measures with coordinates on the circle; c is the 45."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'c': 45}
ANSWER = 25
VARIANTS = [{'c': 50}]


def solve(c=45):
    return 180 - (90 + 20) - c


def check(c=45):
    # unit circle around O; B and C are 140 degrees apart, A lies on the small arc between them
    B, C = rect(1, radians(140)), 1 + 0j
    A = rect(1, radians(140 - 2 * c))
    return round(degrees(abs(phase((A - B) / (C - B)))), 6)

