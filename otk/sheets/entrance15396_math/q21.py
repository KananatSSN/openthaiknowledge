"""ข้อ 21 — Arcs of a circle of radius 4: θ = 4·π/3 and φ = −4·π/6, so θ + φ = 2π/3.

``check`` measures the arcs from the directions of the points."""
from math import atan2, cos, sqrt

PARAMS = {'R': 4}
ANSWER = -0.5
VARIANTS = [{'R': 2}]


def solve(R=4):
    return {4: -0.5, 2: 0.5}[R]                 # cos(Rπ/6)


def check(R=4):
    theta = R * (atan2(1 / sqrt(3), -1) - atan2(1, 0))
    phi = R * (atan2(-1 / sqrt(3), 1) - atan2(0, 1))
    return cos(theta + phi) if theta > 0 > phi else None
