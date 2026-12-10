"""ข้อ 8 — lim_{x→−∞}(a x − √(x² − 5x))/x (a = 4): for x < 0, √(x² − 5x) = −x√(1 − 5/x), so the ratio tends to a + 1 = 5.

The answer is a + 1. ``check`` evaluates at x = −10⁸.
"""

import math

PARAMS = {"a": 4.0}
ANSWER = 5.0
VARIANTS = [{"a": 1.0}, {"a": -2.0}, {"a": 0.5}]
TOL = 1e-6


def solve(a=4.0):
    return a + 1


def check(a=4.0):
    x = -1e8
    return (a * x - math.sqrt(x * x - 5 * x)) / x
