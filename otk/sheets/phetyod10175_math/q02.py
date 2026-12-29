"""ข้อ 2 — L passes through the centre (2, −1), so AB = 6; C is 3 from 4x + 3y − 5 = 0: area 9.

``check`` finds A and B and uses coordinates."""
from math import sqrt

PARAMS = {'cy': -2}
ANSWER = 9
VARIANTS = [{'cy': 6}]


def solve(cy=-2):
    return abs(4 * -1 + 3 * cy - 5) / 5 * 2 * sqrt(4 + 1 + 4) / 2


def check(cy=-2):
    # points (2 + 3t, −1 − 4t) with 25t² = 9
    (ax, ay), (bx, by) = [(2 + 3 * t, -1 - 4 * t) for t in (0.6, -0.6)]
    assert abs(ax * ax + ay * ay - 4 * ax + 2 * ay - 4) < 1e-9
    return abs((ax + 1) * (by - cy) - (bx + 1) * (ay - cy)) / 2
