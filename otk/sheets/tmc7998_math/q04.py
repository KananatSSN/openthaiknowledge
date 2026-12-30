"""ข้อ 4 — The arc AB is 40°, so the angle at F on the circle is 20°.

``check`` measures the angle with coordinates; n is the number of sides."""
from math import acos, cos, degrees, hypot, pi, sin

PARAMS = {'n': 9}
ANSWER = 20
TOL = 1e-6
VARIANTS = [{'n': 12}]


def solve(n=9):
    return 180 / n


def check(n=9):
    a, b, f = ((cos(2 * pi * k / n), sin(2 * pi * k / n)) for k in (0, 1, 5))
    u, v = (a[0] - f[0], a[1] - f[1]), (b[0] - f[0], b[1] - f[1])
    return degrees(acos((u[0] * v[0] + u[1] * v[1]) / hypot(*u) / hypot(*v)))

