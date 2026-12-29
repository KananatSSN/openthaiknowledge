"""ข้อ 26 — cos 2A = −7/25, tan 2A = −24/7, cos 4A = −527/625: −0.28 − 3.4286 + 0.8432 = −2.87.

``check`` uses the angle itself."""
from math import acos, cos, tan

PARAMS = {'c': 0.6}
ANSWER = -2.87
VARIANTS = [{'c': 0.8}]


def solve(c=0.6):
    c2 = 2 * c * c - 1
    s2 = 2 * c * (1 - c * c) ** 0.5
    return round(c2 + s2 / c2 - (2 * c2 * c2 - 1), 2)


def check(c=0.6):
    A = acos(c)
    return round(cos(2 * A) + tan(2 * A) - cos(4 * A), 2)
