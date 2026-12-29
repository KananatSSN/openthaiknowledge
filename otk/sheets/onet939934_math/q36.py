"""ข้อ 36 — The height is 14 tan A = 14·0.6/0.8.

``check`` finds the line of sight first."""
from math import sqrt

PARAMS = {'shadow': 14}
ANSWER = 10.5
VARIANTS = [{'shadow': 20}]


def solve(shadow=14):
    return shadow * 0.6 / 0.8


def check(shadow=14):
    sight = shadow / 0.8
    return sqrt(sight ** 2 - shadow ** 2)
