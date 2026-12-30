"""ข้อ 44 — a = −3, b = 2x/√(2x² + 1) at 2 = 4/3 and 2c = 4/3: abc = −8/3.

``check`` takes a from the numerator, the limit numerically and c from the right side; k is the number under the root."""
from math import sqrt

PARAMS = {'k': 1}
ANSWER = -8 / 3
VARIANTS = [{'k': 8}]
TOL = 1e-6


def solve(k=1):
    s = sqrt(8 + k)
    b = 4 / s
    return -s * b * b / 2


def check(k=1):
    a = -sqrt(2 * 2 * 2 + k)

    def left(h):
        x = 2 - h
        return (sqrt(2 * x * x + k) + a) / (x - 2)
    b = 2 * left(1e-4) - left(2e-4)
    c = b * (2 - 1) / 2
    return a * b * c
