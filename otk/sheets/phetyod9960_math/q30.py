"""ข้อ 30 — det = (2 + sin x)(4 cos A − √7) = 0 gives cos A = √7/4, sin(A/2) = (√7 − 1)/4 and the value 1.

``check`` solves for the angle A numerically."""
from math import cos, pi, sin, sqrt

PARAMS = {'r': 7}
ANSWER = 1
VARIANTS = [{'r': 4}]


def solve(r=7):
    c = sqrt(r) / 4
    return 4 * (c - sqrt((1 - c) / 2))


def check(r=7):
    x, lo, hi = 0.7, 0.0, pi
    for _ in range(100):
        t = (lo + hi) / 2
        det = (8 + 4 * sin(x)) * cos(t) - sqrt(r) * (2 + sin(x))
        lo, hi = (t, hi) if det > 0 else (lo, t)
    return 4 * (cos(lo) - sin(lo / 2))
