"""ข้อ 10 — 90 − 25 − 25.

``check`` folds with coordinates; a is the angle with the lower edge."""
from math import acos, cos, degrees, radians, sin

PARAMS = {'a': 25}
ANSWER = 40
TOL = 1e-06
VARIANTS = [{'a': 20}]


def solve(a=25):
    return 90 - 2 * a


def check(a=25):
    # corner at 0, the diagonal goes down by the angle a; mirror the upper edge in it
    t = radians(-a)
    x, y = cos(2 * t), sin(2 * t)
    return round(degrees(acos(-y)), 6) if x > 0 else None

