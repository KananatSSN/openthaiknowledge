"""ข้อ 10 — lim_{x→−∞}(2x + √(4x² + b x)) (b = 4): rationalize: −b x/(2x − √(4x² + b x)); for x < 0 the denominator ≈ 4x, so −b/4 = −1.

The answer is −b/4. ``check`` evaluates the rationalized form at x = −10⁹.
"""

import math

PARAMS = {"b": 4.0}
ANSWER = -1.0
VARIANTS = [{"b": -8.0}, {"b": 1.0}, {"b": 12.0}]
TOL = 1e-6


def solve(b=4.0):
    return -b / 4


def check(b=4.0):
    x = -1e9
    return -b * x / (2 * x - math.sqrt(4 * x * x + b * x))
