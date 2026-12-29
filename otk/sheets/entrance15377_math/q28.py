"""ข้อ 28 — f = x² − 6; h′ = 2ff′√x + f²/(2√x) at x = 4.

``check`` takes a small difference quotient."""
from math import sqrt

PARAMS = {'c': -6, 'x': 4}
ANSWER = 345
TOL = 1e-6
VARIANTS = [{'c': -10}, {'x': 9}]


def solve(c=-6, x=4):
    f = x * x + c
    return 2 * f * 2 * x * sqrt(x) + f * f / (2 * sqrt(x))


def check(c=-6, x=4):
    def h(t):
        return (t * t + c) ** 2 * sqrt(t)
    e = 1e-5
    return (h(x + e) - h(x - e)) / (2 * e)
