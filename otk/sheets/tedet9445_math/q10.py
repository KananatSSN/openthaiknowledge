"""ข้อ 10 — The mirrors are parallel, so all the angles are 40°.

``check`` reflects the direction of the light twice; a is the 40°."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'a': 40}
ANSWER = 40
VARIANTS = [{'a': 35}]


def solve(a=40):
    return a


def check(a=40):
    ray = 1 + 0j
    mirror = rect(1, -radians(a))                # falls to the right
    for _ in range(2):
        ray = mirror * mirror * ray.conjugate()
    return round(degrees(abs(phase(ray / mirror))), 9)

