"""ข้อ 4 — The inner angles are 63° and 46°, so x = 180 − 63 − 46 = 71.

``check`` builds the triangle with coordinates; a and b are the outer angles."""
from math import atan2, degrees, radians, tan

PARAMS = {'a': 117, 'b': 134}
ANSWER = 71
TOL = 1e-6
VARIANTS = [{'a': 120, 'b': 100}]


def solve(a=117, b=134):
    return a + b - 180


def check(a=117, b=134):
    s, t = tan(radians(180 - a)), tan(radians(180 - b))
    x = t / (s + t)                                         # the two corners are (0, 0) and (1, 0)
    y = s * x
    return degrees(atan2(-y, 1 - x) - atan2(-y, -x)) % 360

