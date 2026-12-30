"""ข้อ 17 — The arcs BC and DE are 12° and 24°, so ∠EQD = (12° + 24°)/2 = 18°.

``check`` finds Q with coordinates; first is the chord BD by its angles on the circle."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'first': (60, 120)}
ANSWER = 18
TOL = 1e-6
VARIANTS = [{'first': (60, 130)}]


def solve(first=(60, 120)):
    b, d = first                                                # C is at 72° and E at 144°
    return ((72 - b) + (144 - d)) / 2


def check(first=(60, 120)):
    b, d, c, e = ((cos(radians(t)), sin(radians(t))) for t in (*first, 72, 144))
    ux, uy, vx, vy = d[0] - b[0], d[1] - b[1], e[0] - c[0], e[1] - c[1]
    t = ((c[0] - b[0]) * vy - (c[1] - b[1]) * vx) / (ux * vy - uy * vx)
    q = (b[0] + t * ux, b[1] + t * uy)
    a = abs(degrees(atan2(e[1] - q[1], e[0] - q[0]) - atan2(d[1] - q[1], d[0] - q[0])))
    return min(a, 360 - a)

