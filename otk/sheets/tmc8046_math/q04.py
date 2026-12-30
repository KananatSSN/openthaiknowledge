"""ข้อ 4 — (90° − 41°) + (90° − 48°) = 91°.

``check`` uses coordinates; abf and edc are the two angles."""
from math import atan2, degrees, radians, tan

PARAMS = {'abf': 41, 'edc': 48}
ANSWER = 91
TOL = 1e-6
VARIANTS = [{'abf': 30, 'edc': 50}]


def solve(abf=41, edc=48):
    return 180 - abf - edc


def check(abf=41, edc=48):
    # A(0, 0), B(0, 3), C(4, 3), D(4, 0)
    f = 3 * tan(radians(abf))
    e = 4 / tan(radians(edc))
    return degrees(atan2(3, f)) + degrees(atan2(e, 4))

