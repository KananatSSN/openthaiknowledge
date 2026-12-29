"""ข้อ 8 — tan 165° = tan(120° + 45°) = (1 − √3)/(1 + √3).

``check`` divides sine by cosine."""
from math import cos, pi, sin, sqrt

PARAMS = {'n': 11}
ANSWER = -0.2679491924311227
VARIANTS = [{'n': 7}, {'n': 5}]


def solve(n=11):
    t = {120: -sqrt(3), 60: sqrt(3), 30: 1 / sqrt(3)}[15 * n - 45]
    return (t + 1) / (1 - t)


def check(n=11):
    return sin(n * pi / 12) / cos(n * pi / 12)
