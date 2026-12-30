"""ข้อ 11 — Two angles of 45° leave 90° for the top: 10 · 10/2 = 50. The answer is the option number.

``check`` computes the angle and the area; b is the 45."""
from math import cos, radians, sin

PARAMS = {'b': 45}
ANSWER = 1
VARIANTS = [{'b': 15}]


def solve(b=45):
    # the altitude to one leg is the other leg only for a right angle
    return 1 if 180 - 2 * b == 90 else None


def check(b=45):
    area = 10 * 10 * sin(radians(180 - 2 * b)) / 2
    right = abs(cos(radians(180 - 2 * b))) < 1e-9
    for k, (r, s) in enumerate(((True, 50), (True, 100), (False, 50), (False, 100)), 1):
        if r == right and abs(area - s) < 1e-9:
            return k

