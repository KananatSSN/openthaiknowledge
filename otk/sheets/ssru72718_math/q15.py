"""ข้อ 15 — lim_{x→−∞}(√(c + x²) + x + 2) (c = 2): √(x² + c) + x = c/(√(x² + c) − x) → 0, so the limit is 2.

The answer is the limit. ``check`` evaluates in the rationalized form at x = −10⁸ (the plain form cancels catastrophically).
"""

import math

PARAMS = {"c": 2.0}
ANSWER = 2.0
VARIANTS = [{"c": 0.0}, {"c": 5.0}, {"c": 100.0}]
TOL = 1e-6


def solve(c=2.0):
    return 2.0


def check(c=2.0):
    x = -1e8
    return c / (math.sqrt(x * x + c) - x) + 2
