"""ข้อ 12 — r² = 1.54 · 7/22 = 0.49, r = 0.7, and 2 · 22/7 · 0.7 · 3 = 13.2.

``check`` searches the radius in centimetres; h is the 3."""
from math import sqrt

PARAMS = {'h': 3}
ANSWER = 13.2
TOL = 1e-09
VARIANTS = [{'h': 2}]


def solve(h=3):
    return 2 * 22 / 7 * sqrt(1.54 * 7 / 22) * h


def check(h=3):
    r = next(k for k in range(1, 500) if 22 * k * k == 7 * 15400)
    return 44 * r * h * 100 / 7 / 10000

