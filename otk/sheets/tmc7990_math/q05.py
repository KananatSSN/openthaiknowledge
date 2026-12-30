"""ข้อ 5 — C is 72° and B is 60° from A on the circle, so ∠CAB = 12°/2 = 6°.

``check`` measures the angle with coordinates; n is the number of corners of the hexagon."""
from math import acos, cos, degrees, hypot, pi, sin

PARAMS = {'n': 6}
ANSWER = 6
VARIANTS = [{'n': 8}]


def solve(n=6):
    return (72 - 360 / n) / 2


def check(n=6):
    B, C = (cos(2 * pi / n), sin(2 * pi / n)), (cos(2 * pi / 5), sin(2 * pi / 5))
    u, v = (B[0] - 1, B[1]), (C[0] - 1, C[1])
    return round(degrees(acos((u[0] * v[0] + u[1] * v[1]) / hypot(*u) / hypot(*v))), 6)
