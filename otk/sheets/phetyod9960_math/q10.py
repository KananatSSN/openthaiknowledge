"""ข้อ 10 — With u = 3^√(…): 3u² − 28u + 9 = 0, u = 9 (u = 1/3 is impossible), so x² + x − 2 = 4 and |A − B| = 5.

``check`` bisects the original equation on both sides of the axis."""
from math import sqrt

PARAMS = {'c': -2}
ANSWER = 5
VARIANTS = [{'c': -8}]


def solve(c=-2):
    return sqrt(1 - 4 * (c - 2 ** 2))


def check(c=-2):
    edge = sqrt(1 - 4 * c) / 2

    def left(d):
        r = sqrt(max(0.0, (d * d - edge * edge)))
        return 3 ** (1 + r) + 9 * 3 ** -r - 28
    # left() starts at 3 + 9 − 28 < 0, falls first and then rises for good
    lo, hi = edge, edge + 10
    for _ in range(100):
        d = (lo + hi) / 2
        lo, hi = (d, hi) if left(d) < 0 else (lo, d)
    return 2 * lo
