"""ข้อ 13 — หมุนรอบแกน y: shells 2π∫₀^{x₁} x((c − x²) − (m x − 1))dx = 2π∫₀¹(4x − 3x² − x³)dx = 2π(3/4) = 3π/2.

The answer is 3π/2. ``solve`` uses polynomial antiderivatives; ``check`` Gauss quadrature (``_region``).
"""

import math

from otk.sheets._shared.calculus import gauss

from ._region import meet

PARAMS = {"c": 3.0, "m": 3.0}
ANSWER = 1.5 * math.pi
VARIANTS = [{"c": 8.0}, {"m": 0.0}, {"c": 5.0, "m": 1.0}]
TOL = 1e-9


def solve(c=3.0, m=3.0):
    x1 = meet(c, m)
    # x(c + 1 − m x − x²) integrates to (c + 1)x²/2 − m x³/3 − x⁴/4
    return 2 * math.pi * ((c + 1) * x1 ** 2 / 2 - m * x1 ** 3 / 3 - x1 ** 4 / 4)


def check(c=3.0, m=3.0):
    return 2 * math.pi * gauss(lambda x: x * ((c - x * x) - (m * x - 1)), 0.0, meet(c, m))
