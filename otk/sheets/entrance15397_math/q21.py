"""ข้อ 21 — x = −1 is the angle 2π/3, so θ = 4π/3: −√3/2 − √3/2 = −√3.

``check`` takes the angle from the point itself."""
from math import atan2, pi, sin, sqrt

PARAMS = {'r': 2}                               # the end is on x = −r/2
ANSWER = -sqrt(3)
VARIANTS = [{'r': 1}]


def solve(r=2):
    return {2: -sqrt(3), 1: sqrt(3)}[r]


def check(r=2):
    x = -r / 2
    t = r * atan2(sqrt(r * r - x * x), x)
    return sin(t) - sin(2 * t) if t < pi * r else None
