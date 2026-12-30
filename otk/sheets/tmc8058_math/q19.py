"""ข้อ 19 — 35 = 16 + 9 − 4u·v gives u·v = −5/2, and |u − 2v|² = 4 + 36 + 10 = 50.

``check`` places the vectors in the plane; s is |2u − v|²."""
from math import acos, cos, hypot, sin

PARAMS = {'s': 35}
ANSWER = 50 ** 0.5
VARIANTS = [{'s': 13}]


def solve(s=35):
    return (4 + 36 - (25 - s)) ** 0.5


def check(s=35):
    # law of cosines in the triangle with sides 4 and 3
    t = acos((16 + 9 - s) / 24)
    v = (3 * cos(t), 3 * sin(t))
    assert abs(hypot(4 - v[0], v[1]) ** 2 - s) < 1e-9
    return hypot(2 - 2 * v[0], 2 * v[1])
