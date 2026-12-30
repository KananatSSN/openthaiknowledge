"""ข้อ 16 — The perimeter of the base is 1, the side 1/6 and the area 6 · (√3/4)/36 = √3/24.

``check`` adds triangles with the formula for polygons; side_area is the area of the sides."""
from math import cos, pi, sin, sqrt

PARAMS = {'side_area': 1}
ANSWER = sqrt(3) / 24
TOL = 1e-9
VARIANTS = [{'side_area': 2}]


def solve(side_area=1):
    return 6 * sqrt(3) / 4 * (side_area / 6) ** 2


def check(side_area=1):
    r = side_area / 6
    pts = [(r * cos(pi * k / 3), r * sin(pi * k / 3)) for k in range(6)]
    return sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(pts, pts[1:] + pts[:1])) / 2

