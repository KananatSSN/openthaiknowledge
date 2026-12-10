"""ข้อ 16 — f(x) = cos x/(1 − sin x): f′ = 1/(1 − sin x), f′(0) = 1. ``check``: central difference."""

import math

PARAMS = {"x0": 0.0}
ANSWER = 1.0
VARIANTS = [{"x0": 0.5}, {"x0": -1.0}, {"x0": 3.0}]
TOL = 1e-7


def solve(x0=0.0):
    return 1 / (1 - math.sin(x0))


def check(x0=0.0):
    def f(x):
        return math.cos(x) / (1 - math.sin(x))

    h = 1e-5
    return (f(x0 + h) - f(x0 - h)) / (2 * h)
