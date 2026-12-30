"""ข้อ 2 — The quotient is sin² + sin·cos + cos² = 1 + (1/2) sin 150° = 5/4.

``check`` evaluates it; d is the angle in degrees."""
from math import cos, radians, sin

PARAMS = {'d': 75}
ANSWER = 5 / 4
VARIANTS = [{'d': 60}]


def solve(d=75):
    return 1 + sin(radians(2 * d)) / 2


def check(d=75):
    s, c = sin(radians(d)), cos(radians(d))
    return (s ** 3 - c ** 3) / (s - c)
