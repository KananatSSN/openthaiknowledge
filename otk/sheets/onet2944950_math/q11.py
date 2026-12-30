"""ข้อ 11 — x/10 = 6/(x + 7) gives x² + 7x = 60, so x = 5.

``check`` tries the lengths in tenths; s is the 10."""
from math import sqrt

PARAMS = {'s': 10}
ANSWER = 5
VARIANTS = [{'s': 3}]


def solve(s=10):
    return (sqrt(49 + 24 * s) - 7) / 2


def check(s=10):
    return next(k / 10 for k in range(1, 1000) if k * (60 + k + 10) == 6 * s * 100)

