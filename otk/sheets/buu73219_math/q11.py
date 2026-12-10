"""ข้อ 11 — lim_{x→−∞}(a x + √(x² − 1))/(x + 1) (a = 3): for x < 0, √(x² − 1) ≈ −x, so the ratio tends to a − 1 = 2.

The answer is a − 1. ``check`` evaluates at x = −10⁸.
"""

import math

PARAMS = {"a": 3.0}
ANSWER = 2.0
VARIANTS = [{"a": 1.0}, {"a": -2.0}, {"a": 5.0}]
TOL = 1e-6


def solve(a=3.0):
    return a - 1


def check(a=3.0):
    x = -1e8
    return (a * x + math.sqrt(x * x - 1)) / (x + 1)
