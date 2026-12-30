"""ข้อ 29 — The three corners of XYZ are congruent triangles with the sides 2 and 3 round an angle of 60°: 4 + 9 − 6.

``check`` takes the corners away from the large triangle; b is the 9."""
from math import isqrt

PARAMS = {'b': 9}
ANSWER = 7
VARIANTS = [{'b': 16}]


def solve(b=9):
    return 4 + b - 2 * isqrt(b)


def check(b=9):
    s, t = 2, isqrt(b)                       # sides, with areas measured in side squares
    whole = (s + t) ** 2
    return whole - 3 * s * t

