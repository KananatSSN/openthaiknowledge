"""ข้อ 20 — x²/49 + y²/40 = 1; at y = √30, x = ±7/2, so the diagonals are 2√40 and 7.

``check`` finds the points by adding distances and uses the shoelace rule."""
from math import hypot, sqrt

PARAMS = {'c': 3, 'total': 14, 'y2': 30}
ANSWER = 44.27188724235731
VARIANTS = [{'y2': 10}, {'c': 2}]


def solve(c=3, total=14, y2=30):
    b2 = total * total / 4 - c * c
    return sqrt(b2) * total * sqrt(1 - y2 / b2)


def check(c=3, total=14, y2=30):
    def reach(point):
        lo, hi = 0.0, 50.0
        for _ in range(100):
            t = (lo + hi) / 2
            x, y = point(t)
            lo, hi = (t, hi) if hypot(x - c, y) + hypot(x + c, y) < total else (lo, t)
        return lo
    top, side, h = reach(lambda t: (0, t)), reach(lambda t: (t, sqrt(y2))), sqrt(y2)
    pts = [(0, top), (side, h), (0, -top), (-side, h)]
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))) / 2
