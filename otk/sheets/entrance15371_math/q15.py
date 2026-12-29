"""ข้อ 15 — a = 3, c = 2, b² = 5; the minor axis is 2√5, so r² = 20 and the constant is 5 − 20.

``check`` measures the ellipse by its two distances to the foci."""
from math import hypot

PARAMS = {'f': 5}                               # the focus (f, 1)
ANSWER = -15                                    # x² + y² + 4x − 2y + this = 0
VARIANTS = [{'f': 4}, {'f': 5.5}]


def solve(f=5):
    return 5 - 4 * (9 - (f - 3) ** 2)


def check(f=5):
    g = 6 - f
    total = hypot(0 - f, 0) + hypot(0 - g, 0)   # from the point (0, 1)
    lo, hi = 0.0, 50.0
    for _ in range(200):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if hypot(3 - f, y) + hypot(3 - g, y) < total else (lo, y)
    x, y = -2 + 2 * lo, 1                       # a point of the circle
    return -(x * x + y * y + 4 * x - 2 * y)
