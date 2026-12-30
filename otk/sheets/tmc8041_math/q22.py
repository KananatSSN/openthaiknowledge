"""ข้อ 22 — 2x + 4yy′ + 3 + 4y′ = 0 at (0, −2) gives y′ = 3/4.

``check`` measures the slope of a very short chord; b is the 3 in 3x."""
from math import sqrt

PARAMS = {'b': 3}
ANSWER = 3 / 4
VARIANTS = [{'b': 2}]
TOL = 1e-6


def solve(b=3):
    return b / 4


def check(b=3):
    def y(x):
        return (-4 - sqrt(16 - 8 * (x * x + b * x))) / 4
    assert y(0) == -2
    h = 1e-5
    return (y(h) - y(-h)) / (2 * h)
