"""ข้อ 24 — x − 1 = (9 − x)² gives x² − 19x + 82 = 0, so x² − 19x = −82.

√(x + √(x − 1)) = r; the answer is x² − (2r² + 1)x. ``check`` bisects for x."""
import math

PARAMS = {'r': 3}
ANSWER = -82
VARIANTS = [{'r': 2}, {'r': 4}, {'r': 5}]


def solve(r=3):
    return -(r ** 4 + 1)


def check(r=3):
    lo, hi = 1.0, float(r * r)
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if math.sqrt(x + math.sqrt(x - 1)) < r else (lo, x)
    return x * x - (2 * r * r + 1) * x
