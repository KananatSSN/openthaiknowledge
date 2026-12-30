"""ข้อ 6 — Two of the heights are the legs: 1 and 0.75, so x = 0.75 (and 0.6 = 1 · 0.75/1.25).

``check`` finds the scale with Heron's formula; h holds the three heights."""
from math import sqrt

PARAMS = {'h': (0.6, 0.75, 1)}
ANSWER = 0.75
TOL = 1e-6
VARIANTS = [{'h': (6, 7.5, 10)}]


def solve(h=(0.6, 0.75, 1)):
    return sorted(h)[1]


def check(h=(0.6, 0.75, 1)):
    # sides are 2S/h, and 1/S² = (Σ1/h)(…)(…)(…)
    a, b, c = (1 / v for v in h)
    area = 1 / sqrt((a + b + c) * (a + b - c) * (b + c - a) * (c + a - b))
    return min(2 * area / v for v in h)

