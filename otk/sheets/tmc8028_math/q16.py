"""ข้อ 16 — ∠EAF = ∠CAB = 77° and ∠AEC = 45° (AE = AC, ∠CAE = 90°), so ∠AFE = 180° − 77° − 45° = 58°.

``check`` uses coordinates; a is the 77 and b the 44."""
from math import acos, cos, degrees, hypot, radians, sin

PARAMS = {'a': 77, 'b': 44}
ANSWER = 58
TOL = 1e-6
VARIANTS = [{'a': 70, 'b': 50}]


def solve(a=77, b=44):
    return 180 - 45 - a


def check(a=77, b=44):
    ac = sin(radians(b)) / sin(radians(a + b))                  # AB = 1
    c = (ac * cos(radians(a)), ac * sin(radians(a)))
    e = (-c[1], c[0])                                           # C turned by 90°; D = (0, 1)
    t = c[0] / (c[0] - e[0])                                    # CE meets the line x = 0
    f = (0.0, c[1] + t * (e[1] - c[1]))
    u, v = (0 - f[0], 0 - f[1]), (e[0] - f[0], e[1] - f[1])
    return degrees(acos((u[0] * v[0] + u[1] * v[1]) / hypot(*u) / hypot(*v)))

