"""ข้อ 76 — Corresponding angles are equal: x + 35 = 125, so x = 90.

``check`` goes through the angle on the other side of the transversal."""

PARAMS = {'add': 35, 'angle': 125}
ANSWER = 90
VARIANTS = [{'add': 20}, {'angle': 110}, {'add': 48, 'angle': 131}]


def solve(add=35, angle=125):
    return angle - add


def check(add=35, angle=125):
    beside = 180 - angle                         # equal at both lines as well
    return next(x for x in range(0, 181) if (x + add) + beside == 180)
