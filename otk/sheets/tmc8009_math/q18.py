"""ข้อ 18 — ∠ACB = 112.5°; the area is sin 22.5° · sin 112.5°/(2 sin 45°) = (sin 45°/2)/(2 sin 45°) = 1/4.

``check`` uses coordinates; b is the angle at B."""
from math import cos, radians, sin, tan

PARAMS = {'b': 22.5}
ANSWER = 0.25
TOL = 1e-6
VARIANTS = [{'b': 45}]


def solve(b=22.5):
    return sin(radians(b)) * sin(radians(135 - b)) / (2 * sin(radians(45)))


def check(b=22.5):
    # B(0, 0), C at distance 1, the side AC makes 45° with AB
    x, y = cos(radians(b)), sin(radians(b))
    ab = x + y / tan(radians(45))
    return ab * y / 2

