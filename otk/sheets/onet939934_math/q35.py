"""ข้อ 35 — 2x(2x − 1) = 16 − 2x, so 4x² = 16 and x = 2.

``check`` bisects the printed equation for x > 0."""
from math import sqrt

PARAMS = {'k': 4}                               # 16ᵏ
ANSWER = 2
VARIANTS = [{'k': 9}]


def solve(k=4):
    return sqrt(k)


def check(k=4):
    lo, hi = 0.5, 10.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if (4 ** x) ** (2 * x - 1) < 16 ** k / 2 ** (2 * x) else (lo, x)
    return lo
