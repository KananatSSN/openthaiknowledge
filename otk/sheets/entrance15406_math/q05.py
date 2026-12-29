"""ข้อ 5 — x + y = 6 and xy = 1: 36 − 6 = 30.

``check`` uses decimals."""
from math import sqrt

PARAMS = {'k': 4}
ANSWER = 30
VARIANTS = [{'k': 3}]


def solve(k=4):
    s = (2 * 6 + 2 * 3) // 3                    # ((√6 + √3)² + (√6 − √3)²)/(6 − 3)
    return s * s - 2 - k


def check(k=4):
    x = (sqrt(6) + sqrt(3)) / (sqrt(6) - sqrt(3))
    y = (sqrt(6) - sqrt(3)) / (sqrt(6) + sqrt(3))
    return x * x - k * x * y + y * y
