"""ข้อ 29 — The distance from (1, 2) to y = mx is 1: (m − 2)² = m² + 1, so m = 3/4.

The circle has radius r and centre (r, h). ``check`` reflects the Y axis in the line to the centre."""
import math
from fractions import Fraction

PARAMS = {'r': 1, 'h': 2}
ANSWER = 0.75
VARIANTS = [{'h': 3}, {'r': 2, 'h': 3}, {'r': 3, 'h': 5}]


def solve(r=1, h=2):
    return Fraction(h * h - r * r, 2 * h * r)


def check(r=1, h=2):
    return math.tan(2 * math.atan2(h, r) - math.pi / 2)
