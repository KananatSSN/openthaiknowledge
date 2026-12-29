"""ข้อ 29 — 3g + 1 = (x² + 1)², so g′(1) = 8/3, and f′(1) = 3/4.

``check`` uses small difference quotients."""
from math import sqrt

PARAMS = {'m': 3, 'x': 1}
ANSWER = 3.4166666666666665
TOL = 1e-6
VARIANTS = [{'x': 2}, {'m': 8}]


def solve(m=3, x=1):
    return m / (2 * sqrt(m * x + 1)) + 4 * x * (x * x + 1) / m


def check(m=3, x=1):
    h = 1e-5

    def f(t):
        return sqrt(m * t + 1)

    def g(t):
        return ((t * t + 1) ** 2 - 1) / m
    assert abs(f(g(1.7)) - (1.7 ** 2 + 1)) < 1e-9
    return (f(x + h) - f(x - h) + g(x + h) - g(x - h)) / (2 * h)
