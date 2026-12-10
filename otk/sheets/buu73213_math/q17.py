"""ข้อ 17 — ∫₀^b (x² + 1)dx + ∫₀^{π/2} cos x dx (b = 2) = b³/3 + b + 1 = 17/3.

The answer is 17/3. ``check`` integrates by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 2.0}
ANSWER = 17 / 3
VARIANTS = [{"b": 1.0}, {"b": 3.0}, {"b": 0.5}]
TOL = 1e-10


def solve(b=2.0):
    return b ** 3 / 3 + b + 1


def check(b=2.0):
    return gauss(lambda x: x * x + 1, 0.0, b) + gauss(math.cos, 0.0, math.pi / 2)
