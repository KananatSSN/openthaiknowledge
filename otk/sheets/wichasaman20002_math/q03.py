"""ข้อ 3 — the altitude from A halves BC: 6 and height √(100 − 36) = 8, so tan B = 8/6 = 4/3.

The answer is tan B. ``check`` places B, C, A in coordinates and takes the angle with atan2."""

import math

PARAMS = {'side': 10, 'base': 12}
ANSWER = 4 / 3
VARIANTS = [{'side': 13, 'base': 10}, {'side': 5, 'base': 8}, {'side': 7, 'base': 2}]


def solve(side=10, base=12):
    half = base / 2
    return math.sqrt(side * side - half * half) / half


def check(side=10, base=12):
    B = (0.0, 0.0)                                    # C = (base, 0)
    # A on the perpendicular bisector with AB = side: bisection on its height
    lo, hi = 0.0, float(side)
    for _ in range(200):
        h = (lo + hi) / 2
        lo, hi = (h, hi) if math.dist(B, (base / 2, h)) < side else (lo, h)
    return math.tan(math.atan2(lo, base / 2 - B[0]))
