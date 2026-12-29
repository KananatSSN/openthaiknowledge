"""ข้อ 18 — centre (1, 2), a = 6, b² = 20; x = 0 cuts it at y = 2 ± √(700)/6; the diagonals AB and CD are perpendicular.

``check`` finds C by adding distances and uses the shoelace rule."""
from math import hypot, sqrt

PARAMS = {'f1': -3, 'f2': 5, 'total': 12}
ANSWER = 52.91502622129181
VARIANTS = [{'total': 10}, {'f1': -2, 'f2': 4, 'total': 10}]


def solve(f1=-3, f2=5, total=12):
    a, c, h = total / 2, (f2 - f1) / 2, (f1 + f2) / 2
    half = sqrt((a * a - c * c) * (1 - h * h / (a * a)))
    return 2 * a * 2 * half / 2


def check(f1=-3, f2=5, total=12):
    lo, hi = 0.0, 100.0
    for _ in range(100):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if hypot(f1, y) + hypot(f2, y) < total else (lo, y)
    spare = (total - (f2 - f1)) / 2
    pts = [(f1 - spare, 2), (0, 2 + lo), (f2 + spare, 2), (0, 2 - lo)]
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))) / 2
