"""ข้อ 19 — The common chord lies on y = x + 1 at the distance 2√2 from (4, 1): half of it is √(10 − 8), so AB = 2√2.

``check`` puts the line into the first circle and tests the points in both; c is the 7 of the first circle."""
from math import hypot, sqrt

PARAMS = {'c': 7}
ANSWER = 2 * 2 ** 0.5
VARIANTS = [{'c': 2}]


def solve(c=7):
    # chord: y = x + (12 − c)/5
    m = (12 - c) / 5
    return 2 * sqrt(17 - c - (4 - 1 + m) ** 2 / 2)


def check(c=7):
    m = (12 - c) / 5
    # 2x² + (2m − 10)x + m² − 2m + c = 0
    p, q = 2 * m - 10, m * m - 2 * m + c
    xs = [(-p + s * sqrt(p * p - 8 * q)) / 4 for s in (-1, 1)]
    pts = [(x, x + m) for x in xs]
    for x, y in pts:
        assert abs(x * x + y * y - 8 * x - 2 * y + c) < 1e-9 and abs(x * x + y * y - 3 * x - 7 * y + 12) < 1e-9
    return hypot(pts[0][0] - pts[1][0], pts[0][1] - pts[1][1])
