"""ข้อ 4 — C = 30°, BC = 2 sin 105°, and the area is sin 105° · sin 45° = (√3 + 1)/4.

``check`` finds C with coordinates; b is the angle ABC in degrees."""
from math import radians, sin, tan

PARAMS = {'b': 45}
ANSWER = (3 ** 0.5 + 1) / 4
VARIANTS = [{'b': 30}]


def solve(b=45):
    return sin(radians(105)) * sin(radians(b)) / (2 * sin(radians(105 + b)))


def check(b=45):
    # A = (0, 0), B = (1, 0): y = x tan 105° and y = (1 − x) tan b
    p, q = tan(radians(105)), tan(radians(b))
    x = q / (p + q)
    return x * p / 2
