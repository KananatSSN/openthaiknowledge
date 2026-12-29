"""ข้อ 8 — (9 + x)² = 9(9 + x²) gives x = 9/4 and |u| = 15/4; perpendicularity means |u| = 3|v|, so |v| = 5/4.

``check`` bisects the angle and tests the perpendicular pair; m is the multiple of v."""
from math import acos, pi, sqrt

PARAMS = {'m': 3}
ANSWER = 5 / 4
VARIANTS = [{'m': 2}]


def solve(m=3):
    x = 18 / 8
    return sqrt(9 + x * x) / m


def check(m=3):
    lo, hi = 1.0, 100.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if acos((9 + x) / sqrt((9 + x * x) * 12)) < pi / 6 else (lo, x)
    size = sqrt(9 + lo * lo) / m
    u, v = (3, 0, lo), (0.6 * size, 0.8 * size, 0)
    assert abs(sum((a + m * b) * (a - m * b) for a, b in zip(u, v))) < 1e-9
    return sqrt(sum(b * b for b in v))
