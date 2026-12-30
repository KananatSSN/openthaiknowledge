"""ข้อ 67 — 0 = 9 + 1 + 16 + 2S gives S = −13.

``check`` places the vectors in the plane; c is |c|."""
from math import sqrt

PARAMS = {'c': 4}
ANSWER = -13
VARIANTS = [{'c': 3}]


def solve(c=4):
    return -(10 + c * c) / 2


def check(c=4):
    x = (c * c - 10) / 6          # |a + b|² = 9 + 1 + 6x
    a, b = (3, 0), (x, sqrt(1 - x * x))
    w = (-3 - x, -b[1])
    return round(sum(p[0] * q[0] + p[1] * q[1] for p, q in ((a, b), (b, w), (w, a))), 9)
