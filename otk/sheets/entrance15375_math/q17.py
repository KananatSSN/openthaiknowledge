"""ข้อ 17 — 2a = AB = √40 and c = 4: a² = 10, b² = 6, so y²/10 − x²/6 = 1 is 5x² − 3y² + 30 = 0 and ℓ − k = 27.

``check`` takes two points of the curve, at the vertex and level with a focus, and solves for k and ℓ."""
from math import hypot, sqrt

PARAMS = {'A': (2, 1), 'B': (-4, 3), 'focal': 8}
ANSWER = 27
VARIANTS = [{'focal': 10}, {'B': (-2, 3)}]


def solve(A=(2, 1), B=(-4, 3), focal=8):
    a2 = ((A[0] - B[0]) ** 2 + (A[1] - B[1]) ** 2) / 4
    b2 = focal * focal / 4 - a2
    return 5 * b2 - 5 * b2 / a2


def check(A=(2, 1), B=(-4, 3), focal=8):
    axis, c = hypot(A[0] - B[0], A[1] - B[1]), focal / 2
    lo, hi = 0.0, 1000.0                # the point (x, c) with the difference of distances 2a
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if sqrt(x * x + 4 * c * c) - x > axis else (lo, x)
    # 5x² − kc² + ℓ = 0 and −k(axis/2)² + ℓ = 0
    k = 5 * lo * lo / (c * c - axis * axis / 4)
    return k * axis * axis / 4 - k
