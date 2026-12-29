"""ข้อ 30 — f = x² + 3x + c and g″(1) = 12 + 18 + 2c = 0, so c = −15.

``check`` tries c with exact second differences of g."""
from fractions import Fraction as F

PARAMS = {'n': 3, 'at': 4}
ANSWER = 13
VARIANTS = [{'at': 2}, {'n': 1}]


def solve(n=3, at=4):
    return at * at + n * at - 6 - 3 * n


def check(n=3, at=4):
    h = F(1, 1000)
    for c in range(-60, 61):
        def g(x, c=c):
            return x * x * (x * x + n * x + c)
        # a quartic: the second difference is g″ + 2h² exactly (its fourth derivative is 24)
        if (g(1 + h) - 2 * g(1) + g(1 - h)) / h ** 2 - 2 * h ** 2 == 0:
            return at * at + n * at + c
