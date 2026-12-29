"""ข้อ 6 — tan 30° = 90/AB, so AB = 90√3.

``check`` finds the line of sight and uses Pythagoras."""
from math import radians, sin, sqrt, tan

PARAMS = {'angle': 30}
ANSWER = 90 * 3 ** 0.5
VARIANTS = [{'angle': 45}]


def solve(angle=30):
    return 90 / tan(radians(angle))


def check(angle=30):
    sight = 90 / sin(radians(angle))
    return sqrt(sight ** 2 - 90 ** 2)
