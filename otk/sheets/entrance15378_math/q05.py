"""ข้อ 5 — the upper piece is 1/(√(x + 8) + 3), 1/6 at x = 1, so k = 1/6 and f(2) = 3k.

``check`` takes the limit from values close to 1."""
from math import sqrt

PARAMS = {'c': 8}
ANSWER = 0.5
TOL = 1e-6
VARIANTS = [{'c': 3}, {'c': 15}]


def solve(c=8):
    k = 1 / (2 * sqrt(c + 1))
    return k * (2 * (3 * k + 1.5) - 1)


def check(c=8):
    x = 1 - 1e-6
    k = (sqrt(x + c) - sqrt(1 + c)) / (x - 1)
    at = 3 * k + 1.5
    return k * (at + at - 1)
