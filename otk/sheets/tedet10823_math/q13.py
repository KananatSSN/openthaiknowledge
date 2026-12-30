"""ข้อ 13 — Seven eighths of the ball: 864 · 7/8.

``check`` counts small cubes outside the box; r is the 6."""
from math import pi

PARAMS = {'r': 6}
ANSWER = 756
VARIANTS = [{'r': 4}]


def solve(r=6):
    return 4 * r ** 3 * 7 // 8


def check(r=6):
    n = 40
    cells = sum((2 * x + 1) ** 2 + (2 * y + 1) ** 2 + (2 * z + 1) ** 2 <= 4 * n * n for x in range(n) for y in range(n) for z in range(n))
    # the share of the ball in one octant, with 3 for pi scaled out
    share = cells / n ** 3 / (pi / 6)
    return round(sum(4 * r ** 3 / 8 for corner in range(8) if corner != 7)) if abs(share - 1) < 0.01 else None

