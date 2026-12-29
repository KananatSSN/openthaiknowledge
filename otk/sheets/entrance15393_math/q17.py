"""ข้อ 17 — sin 10° sin 50° sin 70° = sin 30°/4 = 1/8.

``check`` uses decimals."""
from math import pi, sin

PARAMS = {'d': 8}
ANSWER = 1 / 64
VARIANTS = [{'d': 4}]


def solve(d=8):
    return 1 / (8 * d)


def check(d=8):
    return sin(70 * pi / 180) * sin(50 * pi / 180) * sin(10 * pi / 180) / d
