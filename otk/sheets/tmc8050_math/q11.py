"""ข้อ 11 — 1/2 = |u + v|² = 2 + 2 cos θ gives cos θ = −3/4.

``check`` opens the angle until the sum has the right length; h is |u + v|²."""
from math import cos, hypot, pi, sin

PARAMS = {'h': 1 / 2}
ANSWER = -3 / 4
VARIANTS = [{'h': 1}]


def solve(h=1 / 2):
    return h / 2 - 1


def check(h=1 / 2):
    lo, hi = 0.0, pi
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if hypot(1 + cos(t), sin(t)) ** 2 > h else (lo, t)
    return cos(lo)
