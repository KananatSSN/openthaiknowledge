"""ข้อ 29 — Corners of 4, 5 and 6 cm.

``check`` tries the corners; s is the side."""
from fractions import Fraction

PARAMS = {'s': 15}
ANSWER = 30
VARIANTS = [{'s': 17}]


def solve(s=15):
    corners = Fraction(3 * s - 5 - 6 - 4, 2)
    return 5 + 6 + 4 + corners


def check(s=15):
    for x in range(1, s):
        z, y = s - 5 - x, s - 6 - x
        if min(y, z) > 0 and y + z + 4 == s:
            return 5 + 6 + 4 + x + y + z

