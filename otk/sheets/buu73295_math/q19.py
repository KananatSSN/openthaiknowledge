"""ข้อ 15 (digest 19) — the region between y = −x + c (c = 3) and y = −x² + 3x: they meet where x² − 4x + c = 0, x = 1 and 3;
area ∫₁³(−x² + 4x − 3)dx = (x₂ − x₁)³/6 = 4/3.

The answer is the area. ``check`` finds the crossings by bisection and integrates the gap by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 3.0}
ANSWER = 4 / 3
VARIANTS = [{"c": 0.0}, {"c": 2.0}, {"c": -1.0}]
TOL = 1e-9


def solve(c=3.0):
    return (2 * math.sqrt(4 - c)) ** 3 / 6


def check(c=3.0):
    def gap(x):
        return (-x * x + 3 * x) - (-x + c)

    def root(lo, hi):
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if (gap(mid) < 0) == (gap(lo) < 0) else (lo, mid)
        return (lo + hi) / 2

    return gauss(gap, root(-50.0, 2.0), root(2.0, 50.0))
