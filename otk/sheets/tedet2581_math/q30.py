"""ข้อ 30 — AB = 6x² and AC = x, so x = 1/6.

``check`` finds the point by bisection; k is the 8."""
from fractions import Fraction
from math import isqrt, sqrt

PARAMS = {'k': 8}
ANSWER = 5
VARIANTS = [{'k': 18}]


def solve(k=8):
    return Fraction((isqrt(k // 2) - 1) ** 2, k - 2) * 30


def check(k=8):
    lo, hi = 1e-9, 9.0
    for _ in range(200):
        x = (lo + hi) / 2
        ab = k * x * x - 2 * x * x
        ac = sqrt(k * x * x / 2) - x
        lo, hi = (x, hi) if ab < ac else (lo, x)
    return round(30 * ab, 9)
