"""ข้อ 5 — Angle EAB = FAD = 150°, so ∠ABE = ∠ADF = 15°, and ∠DGB = 90° + 15° + 15° = 120°.

``check`` uses coordinates; k is the angle of the outer triangles at A (60° for equilateral, isosceles with apex at F and E)."""
from math import acos, cos, degrees, hypot, radians, sin

PARAMS = {'k': 60}
ANSWER = 120
VARIANTS = [{'k': 40}]


def solve(k=60):
    # AF = AB = AD: the base angles are (90 − k)/2
    return 90 + 2 * (90 - k) / 2


def check(k=60):
    B, D = (1.0, 0.0), (0.0, -1.0)                          # A is the origin
    F, E = (cos(radians(k)), sin(radians(k))), (-sin(radians(k)), -cos(radians(k)))
    # BE: B + s(E − B); DF: D + t(F − D)
    ux, uy, vx, vy = E[0] - B[0], E[1] - B[1], F[0] - D[0], F[1] - D[1]
    det = ux * -vy + uy * vx
    s = ((D[0] - B[0]) * -vy + (D[1] - B[1]) * vx) / det
    G = (B[0] + s * ux, B[1] + s * uy)
    p, q = (D[0] - G[0], D[1] - G[1]), (B[0] - G[0], B[1] - G[1])
    return round(degrees(acos((p[0] * q[0] + p[1] * q[1]) / hypot(*p) / hypot(*q))), 6)
