"""ข้อ 11 — (25° + 30°) + 50°.

``check`` follows the directions of the line; m is the 50°."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'m': 50}
ANSWER = 105
VARIANTS = [{'m': 60}]


def solve(m=50):
    return 25 + 30 + m


def check(m=50):
    d1 = rect(1, -radians(25 + 30))              # comes down to the right
    d2 = -rect(1, radians(m))                    # goes on down to the left
    return round(degrees(abs(phase(d2 / -d1))), 9)

