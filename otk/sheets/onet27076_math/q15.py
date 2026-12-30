"""ข้อ 15 — BE = 20 and BC = 16 give EC = 12 and DE = 8; x² + 8² = (16 − x)² gives x = 6.

``check`` tries the points on the left side; w is the 16."""
from math import hypot, sqrt

PARAMS = {'w': 16}
ANSWER = 6
TOL = 1e-09
VARIANTS = [{'w': 12}]


def solve(w=16):
    e = 20 - sqrt(20 ** 2 - w ** 2)
    return (w * w - e * e) / (2 * w)


def check(w=16):
    # A = (0, x), B = (20, w); the corner (0, w) must land on the bottom edge
    e = next(k for k in range(1, 20) if hypot(20 - k, w) == 20)
    low, high = 0, w
    for _ in range(60):
        x = (low + high) / 2
        low, high = (low, x) if hypot(e, x) > w - x else (x, high)
    return low

