"""ข้อ 13 — The height is 1 m, the area (4 + 6)/2 = 5 m², and one tile has 0.25 m².

``check`` uses the formula with coordinates; b is the longer side."""
from math import radians, tan

PARAMS = {'b': 6}
ANSWER = 20
TOL = 1e-09
VARIANTS = [{'b': 8}]


def solve(b=6):
    h = (b - 4) / 2
    return (4 + b) / 2 * h / 0.25


def check(b=6):
    h = (b - 4) / 2 * tan(radians(45))
    pts = [(0, 0), (b, 0), (b - h, h), (h, h)]
    area = sum(p[0] * r[1] - p[1] * r[0] for p, r in zip(pts, pts[1:] + pts[:1])) / 2
    return area / (0.5 * 0.5)

