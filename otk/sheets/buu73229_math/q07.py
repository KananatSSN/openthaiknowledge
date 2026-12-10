"""ข้อ 7 — lim_{x→−∞}(√(x² + 3x) + a x)/(2x + 3) (a = 3): for x < 0, √(x² + 3x) ≈ −x, so (a − 1)/2 = 1.

The answer is (a − 1)/2. ``check`` evaluates at x = −10⁸.
"""

import math

PARAMS = {"a": 3.0}
ANSWER = 1.0
VARIANTS = [{"a": 1.0}, {"a": -1.0}, {"a": 6.0}]
TOL = 1e-6


def solve(a=3.0):
    return (a - 1) / 2


def check(a=3.0):
    x = -1e8
    return (math.sqrt(x * x + 3 * x) + a * x) / (2 * x + 3)
