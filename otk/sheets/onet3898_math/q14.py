"""ข้อ 14 — The side is 7 and the circumference 22.

``check`` walks along many short chords; a is the 49."""
from math import pi, sin, sqrt

PARAMS = {'a': 49}
ANSWER = 22
TOL = 1e-09
VARIANTS = [{'a': 196}]


def solve(a=49):
    return 22 * sqrt(a) / 7


def check(a=49):
    side = next(k for k in range(1, 100) if k * k == a)
    n = 100000
    return round(n * sin(pi / n) * side * (22 / 7) / pi, 4)

