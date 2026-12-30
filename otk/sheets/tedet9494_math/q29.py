"""ข้อ 29 — 128 + 64 + 32 + 16 + 8.

``check`` uses the triangles; s is the side."""
from fractions import Fraction

PARAMS = {'s': 32}
ANSWER = 248
VARIANTS = [{'s': 16}]


def solve(s=32):
    area = Fraction(s * s)
    total = 0
    for _ in range(5):
        total += (area - area / 2) / 4
        area /= 2
    return total


def check(s=32):
    # legs of the triangles: half of the side, and the next square has half the area
    leg2 = s * s / 4
    total = 0
    for _ in range(5):
        total += leg2 / 2
        leg2 /= 2
    return total

