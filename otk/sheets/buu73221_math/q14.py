"""ข้อ 14 — หมุนรอบเส้น y = −k (k = 1): washers π∫₀^{x₁}((c − x² + k)² − (m x − 1 + k)²)dx = π∫₀¹((4 − x²)² − 9x²)dx
= π(16 − 17/3 + 1/5) = 158π/15.

The answer is 158π/15. ``solve`` expands and integrates the polynomials; ``check`` Gauss quadrature (``_region``).
"""

import math

from otk.sheets._shared.calculus import gauss

from ._region import meet

PARAMS = {"c": 3.0, "m": 3.0, "k": 1.0}
ANSWER = 158 * math.pi / 15
VARIANTS = [{"k": 0.0}, {"c": 8.0}, {"k": 2.0, "m": 1.0}]
TOL = 1e-9


def solve(c=3.0, m=3.0, k=1.0):
    x1 = meet(c, m)
    a = c + k          # outer radius a − x²
    b = k - 1          # inner radius m x + b
    outer = a * a * x1 - 2 * a * x1 ** 3 / 3 + x1 ** 5 / 5
    inner = m * m * x1 ** 3 / 3 + m * b * x1 * x1 + b * b * x1
    return math.pi * (outer - inner)


def check(c=3.0, m=3.0, k=1.0):
    return math.pi * gauss(lambda x: (c - x * x + k) ** 2 - (m * x - 1 + k) ** 2, 0.0, meet(c, m))
