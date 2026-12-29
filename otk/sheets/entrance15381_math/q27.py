"""ข้อ 27 — the limit says f′(4) = 4, and 2x + 2/√x at 4 is 9.

``check`` uses the straight line for f and a small quotient."""
from math import sqrt

PARAMS = {'df': 4, 'k': 4}
ANSWER = 13
TOL = 1e-6
VARIANTS = [{'df': -1}, {'k': 8}]


def solve(df=4, k=4):
    return 2 * 4 + k / (2 * sqrt(4)) + df


def check(df=4, k=4):
    def g(x):
        return x * x + k * sqrt(x) - 4 + df * (x - 4)
    h = 1e-5
    return (g(4 + h) - g(4 - h)) / (2 * h)
