"""ข้อ 14 — x = 2 − √3 and y = 2 + √3: 2 · 14 − 1 = 27.

``check`` computes in floating point; k is the factor of the squares."""
from math import sqrt

PARAMS = {'k': 2}
ANSWER = 27
VARIANTS = [{'k': 3}]


def solve(k=2):
    return 14 * k - 1


def check(k=2):
    r = sqrt(3)
    x, y = (r - 1) / (r + 1), (r + 1) / (r - 1)
    return round(k * x * x - x * y + k * y * y, 9)

