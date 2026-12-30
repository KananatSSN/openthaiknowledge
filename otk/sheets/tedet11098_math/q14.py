"""ข้อ 14 — AE² = 40 − 36, so AB = 2 + 6.

``check`` tries sides and subtracts the corner triangles; s is the area 40."""
from fractions import Fraction
from math import isqrt

PARAMS = {'s': 40}
ANSWER = 8
VARIANTS = [{'s': 45}]


def solve(s=40):
    return 6 + isqrt(s - 36)


def check(s=40):
    return next(a for a in range(7, 50) if a * a - 4 * Fraction(6 * (a - 6), 2) == s)

