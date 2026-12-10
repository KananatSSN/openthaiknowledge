"""ข้อ 3 — หมุนบริเวณระหว่าง y = −1 และ y = (x + 1)² (−1 ≤ x ≤ 1) รอบ x = 1: shells 2π∫₋₁¹(1 − x)((x + 1)² + 1)dx = 2π(10/3) = 20π/3.

The paper asks for the integral only; the answer records its value 20π/3. ``check`` uses washers in y about x = 1 with Gauss
quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 1.0}
ANSWER = 20 * math.pi / 3
VARIANTS = [{"c": 0.0}, {"c": 2.0}, {"c": 0.5}]
TOL = 1e-8
NOTE = "The paper asks for the integral only; the recorded answer is its value."


def solve(c=1.0):
    """Bottom line y = −c: (1 − x)((x + 1)² + c) integrated on [−1, 1]."""
    # (1 − x)(x² + 2x + 1 + c) = −x³ − x² + (1 − c)x + (1 + c)
    return 2 * math.pi * (-2 / 3 + 2 * (1 + c))


def check(c=1.0):
    # at height y the region spans x from max(−1, √y − 1) (curve) … 1: for y ≤ 0 the whole [−1, 1]; for 0 < y ≤ 4, [√y − 1, 1]
    full = gauss(lambda y: math.pi * (2.0 ** 2 - 0.0), -c, 0.0) if c > 0 else 0.0
    part = gauss(lambda s: math.pi * (1 - (s - 1)) ** 2 * 2 * s, 0.0, 2.0)          # y = s², inner radius 0 at x = 1
    return full + part
