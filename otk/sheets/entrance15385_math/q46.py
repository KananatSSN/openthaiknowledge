"""ข้อ 46 — C = (−7, 1), and cos = (−14 + 4)/(√50 · √20).

``check`` takes the angle between the two directions."""
from math import atan2, cos, sqrt

PARAMS = {'k': 3}                               # |AC| : |CB| = 1 : k
ANSWER = -0.31622776601683794
VARIANTS = [{'k': 1}, {'k': 2}]


def solve(k=3):
    c = (-10 * k + 2) / (k + 1), 4 / (k + 1)
    return (2 * c[0] + 4 * c[1]) / (sqrt(c[0] ** 2 + c[1] ** 2) * sqrt(20))


def check(k=3):
    lo, hi = 0.0, 1.0
    for _ in range(100):
        t = (lo + hi) / 2                       # C = A + t(B − A)
        lo, hi = (t, hi) if k * t < 1 - t else (lo, t)
    return cos(atan2(4 * lo, -10 + 12 * lo) - atan2(4, 2))
