"""ข้อ 30 — a = ±3(3, 4)/5, and a · c > 0 picks the plus sign: 9/5 + 12/5.

``check`` turns b by a right angle both ways."""
from math import atan2, cos, pi, sin

PARAMS = {'n': 3}
ANSWER = 21 / 5
VARIANTS = [{'n': 5}]


def solve(n=3):
    return n * (3 + 4) / 5


def check(n=3):
    for turn in (pi / 2, -pi / 2):
        t = atan2(-3, 4) + turn
        x, y = n * cos(t), n * sin(t)
        if -5 * x + 5 * y > 0:
            return x + y
