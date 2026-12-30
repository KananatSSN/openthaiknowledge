"""ข้อ 13 — x = 10/(2 + √2) is cut off, leaving 100 − 2x² = 200√2 − 200.

``check`` measures the regular octagon; s is the 10."""
from math import radians, sqrt, tan

PARAMS = {'s': 10}
ANSWER = 400
VARIANTS = [{'s': 5}]


def solve(s=10):
    return 4 * s * s


def check(s=10):
    side = s * tan(radians(22.5))
    area = 8 * side * (s / 2) / 2
    return next(a - b for a in range(500) for b in range(-500, 1) if abs(a * sqrt(2) + b - area) < 1e-6 and a == -b)

