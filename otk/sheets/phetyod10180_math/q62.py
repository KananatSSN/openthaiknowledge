"""ข้อ 62 — Each of the pairs sin + csc, cos + sec, tan + cot has greatest lower bound 2, so the bound is 6.

``check`` scans each angle; k multiplies csc θ."""
from math import cos, pi, sin, tan

PARAMS = {'k': 1}
ANSWER = 6
VARIANTS = [{'k': 4}]
TOL = 1e-4


def solve(k=1):
    # sin θ + k/sin θ falls on (0, 1] for k ≥ 1
    return 1 + k + 2 + 2


def check(k=1):
    angles = [pi / 2 * i / 10000 for i in range(1, 10000)]
    return (min(sin(t) + k / sin(t) for t in angles) + min(cos(t) + 1 / cos(t) for t in angles)
            + min(tan(t) + 1 / tan(t) for t in angles))
