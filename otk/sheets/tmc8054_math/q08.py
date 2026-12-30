"""ข้อ 8 — The sides that are crossed belong to a small square turned by t: x = 180 − t and y = 90 + t, together 270.

``check`` measures the angles with directions; t is the turn of the small square and corner its angle."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'t': 30, 'corner': 90}
ANSWER = 270
TOL = 1e-6
VARIANTS = [{'t': 40, 'corner': 90}, {'t': 30, 'corner': 100}]


def solve(t=30, corner=90):
    # the quadrilateral of the corner of the big square and one side of the small one: the angles beside x and y
    return 360 - corner


def check(t=30, corner=90):
    # the big corner has one side upwards and one side turned by its angle; the two crossed sides of the small square are parallel
    # and point down to the left, t degrees away from the downward direction
    side = (-sin(radians(t)), -cos(radians(t)))
    up, right = (0.0, 1.0), (sin(radians(corner)), cos(radians(corner)))

    def between(u, v):
        d = abs(degrees(atan2(u[1], u[0]) - atan2(v[1], v[0])))
        return min(d, 360 - d)
    return between(up, side) + between(right, side)

