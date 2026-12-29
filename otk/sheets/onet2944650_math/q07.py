"""ข้อ 7 — AC = 800 cos 60° = 400 and CB = 800 sin 60° = 400√3.

``check`` uses the 30° angle at B and Pythagoras."""
from math import cos, radians, sin, sqrt

PARAMS = {'angle': 60}
ANSWER = 400 + 400 * 3 ** 0.5
VARIANTS = [{'angle': 45}]


def solve(angle=60):
    return 800 * (cos(radians(angle)) + sin(radians(angle)))


def check(angle=60):
    ac = 800 * sin(radians(90 - angle))
    return ac + sqrt(800 ** 2 - ac ** 2)
