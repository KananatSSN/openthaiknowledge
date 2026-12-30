"""ข้อ 11 — The sides are 6 and 12. The perimeters are 4 · 36 = 144 and at four contacts of 6 cm both sides are lost: 144 − 48 = 96.

``check`` lays the rectangles on a grid and counts the outer edges; area is the 72."""
from math import isqrt

PARAMS = {'area': 72}
ANSWER = 96
VARIANTS = [{'area': 50}]


def solve(area=72):
    w = isqrt(area // 2)
    return 4 * 6 * w - 8 * w


def check(area=72):
    w = isqrt(area // 2)
    # in units of the width, around the point (0, 0)
    cells = {(0, 0), (0, 1), (-1, 0), (-2, 0), (-1, -1), (-1, -2), (0, -1), (1, -1)}
    return w * sum((x + dx, y + dy) not in cells for x, y in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))

