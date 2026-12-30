"""ข้อ 17 — The arcs CD and EF are 48° and 36°, so ∠DRC = (48° + 36°)/2 = 42°.

``check`` finds R with coordinates; second names the second chord by its angles on the circle."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'second': (120, 180)}
ANSWER = 42
TOL = 1e-6
VARIANTS = [{'second': (120, 240)}]


def solve(second=(120, 180)):
    d, f = second                                           # C is at 72° and E at 144°
    return ((d - 72) + (f - 144)) / 2


def check(second=(120, 180)):
    c, e, d, f = ((cos(radians(t)), sin(radians(t))) for t in (72, 144, *second))
    ux, uy, vx, vy = e[0] - c[0], e[1] - c[1], f[0] - d[0], f[1] - d[1]
    t = ((d[0] - c[0]) * vy - (d[1] - c[1]) * vx) / (ux * vy - uy * vx)
    r = (c[0] + t * ux, c[1] + t * uy)
    a = abs(degrees(atan2(d[1] - r[1], d[0] - r[0]) - atan2(c[1] - r[1], c[0] - r[0])))
    return min(a, 360 - a)

