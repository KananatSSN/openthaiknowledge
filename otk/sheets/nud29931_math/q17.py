"""ข้อ 17 — a square whose diagonals multiply to 32 has side 4; the shaded part of the corner quarter (side 2) between the midline, the
diagonal and the arc of radius 2 about B is the triangle (area 2) less a 45° sector (π/2): (4 − π)/2 (option 2).

The answer is the area. ``check`` integrates the shaded height column by column.
"""

import math

PARAMS = {"prod": 32.0}
ANSWER = (4 - math.pi) / 2
VARIANTS = [{"prod": 8.0}, {"prod": 72.0}, {"prod": 2.0}]
TOL = 1e-6
NOTE = "The arc's centre (B) is read from the picture."


def solve(prod=32.0):
    s = math.sqrt(prod / 2)                     # the diagonals multiply to d² = 2s²
    h = s / 2
    return h * h / 2 - math.pi * h * h / 8


def check(prod=32.0):
    s = math.sqrt(prod / 2)                     # the diagonals multiply to d² = 2s²
    h = s / 2
    # B at the origin, the corner quarter −h ≤ x, y ≤ 0; shaded: below the diagonal y = x and outside the circle of radius h about B
    n = 200000
    dx = h / n
    area = 0.0
    for i in range(n):
        x = -h + (i + 0.5) * dx
        top = min(x, -math.sqrt(max(h * h - x * x, 0.0)))
        area += max(0.0, top + h) * dx
    return area
