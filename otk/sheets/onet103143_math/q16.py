"""ข้อ 16 — AC and CB are diagonals, both 2 widths long, and the second one is the first turned by 90°, so AB = 2√2 widths.

``ratio`` is the diagonal over the width. ``check`` uses coordinates with C at the origin."""
import math

PARAMS = {'ratio': 2}
ANSWER = 2 * math.sqrt(2)
VARIANTS = [{'ratio': 3}, {'ratio': 1.5}]


def solve(ratio=2):
    return ratio * math.sqrt(2)


def check(ratio=2):
    length = math.sqrt(ratio ** 2 - 1)
    return math.dist((-1, length), (length, 1))
