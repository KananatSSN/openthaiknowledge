"""ข้อ 17 — ACD is equilateral and ABCD is cyclic, so BA + BC = BD = 1 and the triangles fit into an equilateral one with the side BD: √3/4.

``check`` uses coordinates; bd is the length BD."""
from math import cos, pi, sin, sqrt

PARAMS = {'bd': 1}
ANSWER = sqrt(3) / 4
TOL = 1e-9
VARIANTS = [{'bd': 2}]


def solve(bd=1):
    return sqrt(3) / 4 * bd * bd


def check(bd=1):
    # D(0, 0), A(1, 0), C(1/2, √3/2); ∠CAB = 20° and AB = sin 40°/sin 120°
    ab, t = sin(2 * pi / 9) / sin(2 * pi / 3), pi - 4 * pi / 9
    b = (1 + ab * cos(t), ab * sin(t))
    pts = [(0, 0), (1, 0), b, (0.5, sqrt(3) / 2)]
    area = sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(pts, pts[1:] + pts[:1])) / 2
    return area * bd * bd / (b[0] ** 2 + b[1] ** 2)

