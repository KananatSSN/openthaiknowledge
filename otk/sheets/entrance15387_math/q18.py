"""ข้อ 18 — AB = (8, 6), so CD = (1.6, 1.2) and D = (2, 1).

``check`` turns by the angle of AB."""
from math import atan2, cos, sin

PARAMS = {'size': 2}
ANSWER = 3
VARIANTS = [{'size': 7}, {'size': 12}]


def solve(size=2):
    return 0.4 - 0.2 + size * (0.8 + 0.6)


def check(size=2):
    t = atan2(6 - 0, 3 + 5)
    return 2 / 5 + size * cos(t) - 1 / 5 + size * sin(t)
