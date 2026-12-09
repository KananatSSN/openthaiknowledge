"""ข้อ 24 — พื้นที่ระหว่าง y = x² และ y = c − x² (c = 8): they meet at x = ±√(c/2) = ±2; ∫₋₂²(c − 2x²)dx = 32 − 32/3 = 64/3.

The answer is 64/3. ``check`` finds the meeting points by bisection and integrates by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 8.0}
ANSWER = 64 / 3
VARIANTS = [{"c": 2.0}, {"c": 18.0}, {"c": 1.0}]
TOL = 1e-9


def solve(c=8.0):
    r = math.sqrt(c / 2)
    return 2 * (c * r - 2 * r ** 3 / 3)


def check(c=8.0):
    lo, hi = 0.0, c
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if c - 2 * mid * mid > 0 else (lo, mid)
    r = (lo + hi) / 2
    return gauss(lambda x: c - 2 * x * x, -r, r)
