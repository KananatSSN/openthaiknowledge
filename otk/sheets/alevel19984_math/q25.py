"""ข้อ 25 — The dashed tangent runs through (1, 3) and (7, 0), so f′(1) = −3/6 = −1/2.

``check`` uses the angle of the line."""
import math
from fractions import Fraction

PARAMS = {'point': (1, 3), 'foot': 7}
ANSWER = Fraction(-1, 2)
VARIANTS = [{'foot': 4}, {'point': (2, 5)}, {'point': (1, -2), 'foot': 5}]


def solve(point=(1, 3), foot=7):
    return Fraction(0 - point[1], foot - point[0])


def check(point=(1, 3), foot=7):
    return math.tan(math.atan2(0 - point[1], foot - point[0]))
