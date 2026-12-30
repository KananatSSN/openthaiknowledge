"""ข้อ 17 — Putting the triangles together along BD gives a triangle with two sides 5 and the angles 45°: AD + BC = 5√2, so P = 10 + 5√2 = 17.07….

``check`` uses the law of sines for several shapes; s is the 5."""
from math import radians, sin, sqrt

PARAMS = {'s': 5}
ANSWER = 10 + 5 * sqrt(2)
TOL = 1e-9
VARIANTS = [{'s': 6}]


def solve(s=5):
    return s * (2 + sqrt(2))


def check(s=5):
    found = []
    for adb in (60, 75, 100, 120):
        # triangle ABD: angles 45, adb, 135 − adb; triangle CDB: angles 45, 180 − adb at B, adb − 45 at D
        k = s / sin(radians(adb))
        ad = k * sin(radians(135 - adb))
        bc = s / sin(radians(180 - adb)) * sin(radians(adb - 45))
        found.append(2 * s + ad + bc)
    assert max(found) - min(found) < 1e-9
    return found[0]

