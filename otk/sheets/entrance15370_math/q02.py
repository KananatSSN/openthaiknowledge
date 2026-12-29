"""ข้อ 2 — (x + 2)² + 2(y − 1)² = 8: centre (−2, 1), a² = 8, b² = 4 and c = 2, so ½ · 4 · 1.

``check`` finds the ends of the ellipse on its axes and measures the triangle."""
from math import sqrt

PARAMS = {'e': -2}                              # x² + 2y² + 4x − 4y + e = 0
ANSWER = 2
VARIANTS = [{'e': 4}, {'e': -12}]


def solve(e=-2):
    k = 6 - e                                   # (x + 2)² + 2(y − 1)² = k
    return sqrt(k / 2)


def check(e=-2):
    def end(dx, dy):
        lo, hi = 0.0, 100.0
        for _ in range(200):
            t = (lo + hi) / 2
            x, y = -2 + t * dx, 1 + t * dy
            lo, hi = (t, hi) if x * x + 2 * y * y + 4 * x - 4 * y + e < 0 else (lo, t)
        return lo
    c = sqrt(end(1, 0) ** 2 - end(0, 1) ** 2)
    (x1, y1), (x2, y2) = (-2 - c, 1), (-2 + c, 1)
    return abs(x1 * y2 - x2 * y1) / 2
