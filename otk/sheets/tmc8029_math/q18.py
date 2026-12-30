"""ข้อ 18 — ∠CAF = 79° and ∠ACE = 45° (AC = AE, ∠CAE = 90°), so ∠AFC = 180° − 79° − 45° = 56°.

``check`` uses coordinates; a is the 79 and d the 41."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'a': 79, 'd': 41}
ANSWER = 56
TOL = 1e-6
VARIANTS = [{'a': 70, 'd': 50}]


def solve(a=79, d=41):
    return 180 - a - 45


def check(a=79, d=41):
    # A(0, 0), B on the x-axis, C above; E is C turned clockwise by 90°
    b = sin(radians(a + d)) / sin(radians(d))               # AB when AC = 1
    c = (cos(radians(a)), sin(radians(a)))
    e = (c[1], -c[0])
    t = c[1] / (c[1] - e[1])
    f = c[0] + t * (e[0] - c[0])
    assert 0 < f < b
    angle = degrees(atan2(c[1], c[0] - f))
    return 180 - angle

