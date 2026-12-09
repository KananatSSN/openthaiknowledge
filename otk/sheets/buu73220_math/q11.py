"""ข้อ 11 — หมุนรอบเส้น x = −h (h = 5): shells 2π∫(x + h)(top − bottom)dx
= 2π[∫₋₃⁰(x + 5)(3 − 2x − x²)dx + ∫₀^{3/2}(x + 5)(3 − 2x)dx] = 2π(135/4 + 99/8) = 369π/4.

The answer is 369π/4. ``solve`` expands the cubic integrands and uses their antiderivatives; ``check`` Gauss quadrature
(``_region``).
"""

import math

from otk.sheets._shared.calculus import gauss

from ._region import meet, pieces, top

PARAMS = {"m": 2.0, "b": 3.0, "h": 5.0}
ANSWER = 369 * math.pi / 4
VARIANTS = [{"h": 0.0}, {"m": 1.0, "b": 2.0}, {"h": 10.0, "b": 8.0}]
TOL = 1e-9


def _poly_integral(coeffs, lo, hi):
    """coeffs low to high."""
    return sum(c * (hi ** (k + 1) - lo ** (k + 1)) / (k + 1) for k, c in enumerate(coeffs))


def solve(m=2.0, b=3.0, h=5.0):
    x0, x1 = meet(m, b), b / m
    # (x + h)(b − m x − x²) = −x³ − (m + h)x² + (b − m h)x + b h
    left = _poly_integral((b * h, b - m * h, -(m + h), -1.0), x0, 0.0)
    # (x + h)(b − m x) = −m x² + (b − m h)x + b h
    right = _poly_integral((b * h, b - m * h, -m), 0.0, x1)
    return 2 * math.pi * (left + right)


def check(m=2.0, b=3.0, h=5.0):
    return 2 * math.pi * sum(gauss(lambda x, lo=lo: (x + h) * (top(m, b, x) - lo(x)), a, c) for a, c, lo in pieces(m, b))
