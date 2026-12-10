"""ข้อ 2 — หมุนพื้นที่ระหว่าง y = x² + 1 และ y = 2x + 4 (meeting at x = −1, 3) รอบ y = −1: washers
π∫₋₁³((2x + 5)² − (x² + 2)²)dx = π∫₋₁³(−x⁴ + 20x + 21)dx = 576π/5.

The paper asks for the integral only; the answer records its value 576π/5. ``check`` uses shells in y with Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 1.0}
ANSWER = 576 * math.pi / 5
VARIANTS = [{"k": 0.0}, {"k": 2.0}, {"k": 5.0}]
TOL = 1e-8
NOTE = "The paper asks for the integral only; the recorded answer is its value."


def solve(k=1.0):
    """About y = −k: outer radius 2x + 4 + k, inner x² + 1 + k on [−1, 3]."""
    def F(x):
        outer = 4 * x ** 3 / 3 + (4 + k) * 2 * x * x + (4 + k) ** 2 * x
        inner = x ** 5 / 5 + 2 * (1 + k) * x ** 3 / 3 + (1 + k) ** 2 * x
        return outer - inner
    return math.pi * (F(3.0) - F(-1.0))


def check(k=1.0):
    # shells about y = −k: radius y + k, length = right − left of the region at height y (y from 1 to 10)
    def length(y):
        right = math.sqrt(y - 1)
        left = max(-math.sqrt(y - 1), (y - 4) / 2)
        return right - left

    lower = gauss(lambda s: 2 * math.pi * (1 + s * s + k) * (2 * s) * 2 * s, 0.0, math.sqrt(1.0))      # y = 1 + s², y ∈ [1, 2]
    upper = gauss(lambda y: 2 * math.pi * (y + k) * length(y), 2.0, 10.0, 64)
    return lower + upper
