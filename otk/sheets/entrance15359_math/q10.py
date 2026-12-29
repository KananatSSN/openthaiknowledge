"""ข้อ 10 — the law of cosines: |z₁ − z₂|² = r₁² + r₂² − 2r₁r₂ cos(145° − 115°) = 16 + 3 − 12.

``check`` subtracts the two complex numbers."""
from cmath import rect
from math import cos, pi, sqrt

PARAMS = {'s1': 16, 's2': 3, 'a': 145, 'b': 115}
ANSWER = 7
VARIANTS = [{'s1': 4}, {'b': 85}]


def solve(s1=16, s2=3, a=145, b=115):
    return s1 + s2 - 2 * sqrt(s1 * s2) * cos((a - b) * pi / 180)


def check(s1=16, s2=3, a=145, b=115):
    return abs(rect(sqrt(s1), a * pi / 180) - rect(sqrt(s2), b * pi / 180)) ** 2
