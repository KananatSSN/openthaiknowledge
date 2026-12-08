"""ข้อ 10 — f(x) = sinh(−x ln x): f′ = −cosh(x ln x)(ln x + 1); f′(x₀) at x₀ = 1 is −1. ``check``: central difference."""

import math

PARAMS = {"x0": 1.0}
ANSWER = -1.0
VARIANTS = [{"x0": 2.0}, {"x0": 0.5}, {"x0": math.e}]
TOL = 1e-7


def solve(x0=1.0):
    return -math.cosh(x0 * math.log(x0)) * (math.log(x0) + 1)


def check(x0=1.0):
    def f(x):
        return math.sinh(-x * math.log(x))

    h = 1e-5
    return (f(x0 + h) - f(x0 - h)) / (2 * h)
