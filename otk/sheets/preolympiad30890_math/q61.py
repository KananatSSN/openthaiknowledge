"""ข้อ 61 — x = 90 and y = 180 − 60 = 120, so x + 2y = 330.

``slope`` is the 60° angle. ``check`` measures y from coordinates."""
import math

PARAMS = {'slope': 60}
ANSWER = 330
VARIANTS = [{'slope': 45}, {'slope': 70}, {'slope': 35}]


def solve(slope=60):
    return 90 + 2 * (180 - slope)


def check(slope=60):
    dx, dy = 1 / math.tan(math.radians(slope)), 1.0
    down = (-dx, -dy)                            # from the top end back to CD
    y = math.degrees(math.acos(down[0] / math.hypot(*down)))
    x = math.degrees(math.acos(0.0))
    return x + 2 * y
