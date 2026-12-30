"""ข้อ 25 — The rhombus holds two of the triangles and the pyramid has the factor 1/3: 2 · 3 = 6.

``check`` works the volumes out; dc is the side of the rhombus."""
from math import radians, sin, sqrt

PARAMS = {'dc': 1}
ANSWER = 6
TOL = 0.0001
VARIANTS = [{'dc': 2}]


def solve(dc=1):
    return 6 * dc * dc


def check(dc=1):
    h = 7
    prism = dc * dc * sin(radians(60)) * h
    n = 4000
    pyramid = sum(sqrt(3) / 4 * ((i + 0.5) / n) ** 2 * h / n for i in range(n))
    return prism / pyramid
