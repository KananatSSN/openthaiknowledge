"""ข้อ 16 — AC and BD have length 2√3 and make 60°, so AC − BD has length 2√3 as well.

``check`` uses coordinates; s is the side."""
from cmath import rect
from math import cos, pi, sqrt

PARAMS = {'s': 2}
ANSWER = 2 * 3 ** 0.5
VARIANTS = [{'s': 5}]


def solve(s=2):
    d = s * sqrt(3)
    return sqrt(2 * d * d - 2 * d * d * cos(pi / 3))


def check(s=2):
    A, B, C, D = (rect(s, pi * (2 + k) / 3) for k in range(4))
    return abs((C - A) - (D - B))
