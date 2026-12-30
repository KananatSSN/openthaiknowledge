"""ข้อ 13 — AB = 4 and BC² = 16 + 48.

``check`` works with the areas of the three half circles; s is AC² = 48."""
from math import isqrt, pi, sqrt

PARAMS = {'s': 48}
ANSWER = 8
VARIANTS = [{'s': 84}]


def solve(s=48):
    return isqrt(16 + s)


def check(s=48):
    small = 2 * pi
    other = pi * s / 8
    return round(2 * sqrt(2 * (small + other) / pi), 9)  # the half circles on the legs add up

