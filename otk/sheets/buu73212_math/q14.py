"""ข้อ 14 — lim_{x→−∞}(√(x² + b x + 2) + x) (b = −1): rationalize: (b x + 2)/(√(x² + b x + 2) − x); for x < 0 the denominator
≈ −2x, so the limit is −b/2 = 1/2.

The answer is −b/2. ``check`` evaluates the rationalized form at x = −10⁹ (the raw difference cancels catastrophically).
"""

import math

PARAMS = {"b": -1.0}
ANSWER = 0.5
VARIANTS = [{"b": 4.0}, {"b": -6.0}, {"b": 1.0}]
TOL = 1e-6


def solve(b=-1.0):
    return -b / 2


def check(b=-1.0):
    x = -1e9
    return (b * x + 2) / (math.sqrt(x * x + b * x + 2) - x)
