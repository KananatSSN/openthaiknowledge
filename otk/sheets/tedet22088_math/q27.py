"""ข้อ 27 — Each of the five arcs has 60° − 48° = 12°.

``check`` measures the arcs with coordinates and scales them to π = 3; s is the side."""
from fractions import Fraction
from math import cos, hypot, pi, sin

PARAMS = {'s': 28}
ANSWER = 28
TOL = 0.05
VARIANTS = [{'s': 35}]


def solve(s=28):
    return Fraction(5 * (60 - (108 - 60)), 360) * 2 * 3 * s


def check(s=28):
    radius = s / (2 * sin(pi / 5))
    p = [(radius * cos(2 * pi * k / 5), radius * sin(2 * pi * k / 5)) for k in range(5)]
    steps = 36000
    inside = 0
    for i in range(steps):
        t = 2 * pi * (i + 0.5) / steps
        x, y = p[0][0] + s * cos(t), p[0][1] + s * sin(t)
        inside += all(hypot(x - a, y - b) <= s for a, b in p[1:])
    return round(5 * inside / steps * 2 * 3 * s, 2)

