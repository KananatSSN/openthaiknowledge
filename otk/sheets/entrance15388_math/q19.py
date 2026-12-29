"""ข้อ 19 — −5/(2x − 1)² + 3x/√(3x² + 1) = −5 + 3/2.

``check`` takes a quotient."""
from math import sqrt

PARAMS = {'x': 1}
ANSWER = -3.5
TOL = 1e-6
VARIANTS = [{'x': 0}, {'x': 4}]


def solve(x=1):
    return -5 / (2 * x - 1) ** 2 + 3 * x / sqrt(3 * x * x + 1)


def check(x=1):
    def f(t):
        return (3 * t + 1) / (2 * t - 1) + sqrt(3 * t * t + 1)
    return (f(x + 1e-5) - f(x - 1e-5)) / 2e-5
