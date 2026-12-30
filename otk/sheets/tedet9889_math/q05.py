"""ข้อ 5 — The rest has the area 16 − 3 = 13, so the side is √13. The answer is the number under the root.

``check`` adds the two rectangles that are left; p is the 3."""
from math import sqrt

PARAMS = {'p': 3}
ANSWER = 13
VARIANTS = [{'p': 7}]


def solve(p=3):
    return 16 - p


def check(p=3):
    c = sqrt(p)
    return round(sqrt(4 * (4 - c) + (4 - c) * c) ** 2, 9)

