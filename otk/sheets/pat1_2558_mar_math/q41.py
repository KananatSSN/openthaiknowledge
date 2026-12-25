"""ข้อ 41 — 1 + 2a = a + b = b/2 gives a = −⅓, b = ⅔ and 15a + 30b = −5 + 20 = 15.

The left piece is e^(2x) + ka and ``weights`` are 15 and 30. ``check`` estimates the one-sided limits numerically and finds
b by bisection."""
import math
from fractions import Fraction

PARAMS = {'k': 2, 'weights': (15, 30)}
ANSWER = 15
TOL = 1e-3
VARIANTS = [{'k': 3}, {'weights': (3, 9)}, {'k': 5, 'weights': (6, 12)}]


def solve(k, weights):
    b = Fraction(2, 1 + k)
    return weights[0] * -b / 2 + weights[1] * b


def check(k, weights):
    h = 1e-5

    def right(b):
        r = lambda x: (math.sqrt(1 + b * x + 5 * x * x) - 1) / x
        return 2 * r(h) - r(2 * h)
    left = lambda a: 2 * (math.exp(-2 * h) + k * a) - (math.exp(-4 * h) + k * a)
    lo, hi = 0.0, 10.0
    for _ in range(60):
        b = (lo + hi) / 2
        a = right(b) - b
        lo, hi = (b, hi) if left(a) > right(b) else (lo, b)
    return weights[0] * a + weights[1] * b
