"""ข้อ 58 — Differentiating gives f(x) = 7x²√(x − 1), f′(2) = 28 + 14 = 42 and 2f′(2) = 84.

``check`` takes the second difference of the integral."""
from math import sqrt

PARAMS = {'x': 2}
ANSWER = 84
VARIANTS = [{'x': 5}]
TOL = 1e-4


def solve(x=2):
    return 2 * (14 * x * sqrt(x - 1) + 7 * x * x / (2 * sqrt(x - 1)))


def check(x=2):
    def F(t):
        return 2 / 15 * (15 * t * t + 12 * t + 8) * (t - 1) ** 1.5
    h = 1e-3
    return 2 * (F(x + h) - 2 * F(x) + F(x - h)) / h ** 2
