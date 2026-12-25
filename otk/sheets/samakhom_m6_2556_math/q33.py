"""ข้อ 33 — with DC = 1, DB = sin 45°/sin 15° = 1 + √3, half of AD; with 60° between them ∠ABD = 90° and the product is 0.

``r`` is AD/DC. ``check`` puts the points in the plane."""
import math

PARAMS = {'r': 2 + 2 * math.sqrt(3)}
ANSWER = 0
VARIANTS = [{'r': 1}, {'r': 4}, {'r': 8}]


def solve(r):
    d = 1 + math.sqrt(3)
    return d * d - r * d / 2


def check(r):
    # A, D, C on the X axis with D = (0, 0) and C = (1, 0); B above it
    A = (-r, 0.0)
    lo, hi = 0.0, 100.0
    for _ in range(200):
        s = (lo + hi) / 2
        B = (-s / 2, s * math.sqrt(3) / 2)                # 60° from DA
        lo, hi = (s, hi) if math.atan2(B[1], 1 - B[0]) < math.radians(45) else (lo, s)
    B = (-lo / 2, lo * math.sqrt(3) / 2)
    return (B[0] - A[0]) * B[0] + (B[1] - A[1]) * B[1]
