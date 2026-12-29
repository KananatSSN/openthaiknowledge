"""ข้อ 7 — the slope at 1/2 is 3/4, so cos θ = 4/5 and sin²(θ/2) = (1 − 4/5)/2.

``check`` takes the slope from a small step and halves the angle."""
from math import atan, sin, sqrt

PARAMS = {'x': 0.5}
ANSWER = 0.1
TOL = 1e-7
VARIANTS = [{'x': 1.5}, {'x': 0}]


def solve(x=0.5):
    m = abs(2 * (x - 1) * (2 * x - 1.25) + 2 * (x - 1) ** 2)
    return (1 - 1 / sqrt(1 + m * m)) / 2


def check(x=0.5):
    def y(t):
        return (t - 1) ** 2 * (2 * t - 1.25)
    h = 1e-5
    return sin(atan(abs(y(x + h) - y(x - h)) / (2 * h)) / 2) ** 2
