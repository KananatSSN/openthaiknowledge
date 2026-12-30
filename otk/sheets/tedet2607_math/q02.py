"""ข้อ 2 — 3√3 − √2 + 6√2 − 6√3 = 5√2 − 3√3, so 2a + b = 7.

``check`` searches the integers in floating point; c is the 18."""
from math import sqrt

PARAMS = {'c': 18}
ANSWER = 7
VARIANTS = [{'c': 12}]


def solve(c=18):
    return 2 * 5 + 3 - c // 3


def check(c=18):
    v = sqrt(54) / sqrt(2) - 4 / sqrt(8) + 12 * sqrt(3) / sqrt(6) - c / sqrt(3)
    return next(2 * a + b for a in range(-20, 21) for b in range(-20, 21) if abs(a * sqrt(2) + b * sqrt(3) - v) < 1e-9)

