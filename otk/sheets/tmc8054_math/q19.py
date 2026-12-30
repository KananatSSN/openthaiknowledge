"""ข้อ 19 — The heights make a quadrilateral with two right angles at A, so ∠DHC = 180° − 70° = 110°.

``check`` finds H with coordinates; a is the 70."""
from math import atan2, degrees, radians, tan

PARAMS = {'a': 70}
ANSWER = 110
TOL = 1e-6
VARIANTS = [{'a': 55}]


def solve(a=70):
    return 180 - a


def check(a=70):
    # D(0, 0), C(1, 0), the angle at D is 60°
    s, t = tan(radians(60)), tan(radians(120 - a))
    x = t / (s + t)
    y = s * x
    h = x * (1 - x) / y
    return degrees(atan2(-h, 1 - x) - atan2(-h, -x)) % 360 if h > 0 else None

