"""ข้อ 6.2 (digest 19) — ∫₀¹∫_{2x}^{3−x²} f dy dx: the region lies between y = 2x and y = 3 − x² for 0 ≤ x ≤ 1 (meeting at (1, 2));
in the other order it is ∫₀²∫₀^{y/2} f dx dy + ∫₂³∫₀^{√(3−y)} f dx dy.

The answer records the new order's break at y = 2 and top at y = 3, and the value for the test integrands f = 1 and f = xy.
``solve`` integrates in the new order, ``check`` in the original order (Gauss quadrature; y = 3 − s² on the upper part).
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 3.0}
VARIANTS = [{"c": 4.0}, {"c": 5.0}, {"c": 3.5}]
TOL = 1e-10
NOTE = "The paper asks for the bounds only (and a sketch); recorded as the break points and the values of two test integrals."


def solve(c=3.0):
    """Upper curve y = c − x² meets y = 2x at x₁ = −1 + √(1 + c) (1 for c = 3); the region is taken for 0 ≤ x ≤ x₁."""
    x1 = -1 + math.sqrt(1 + c)
    y1 = 2 * x1

    def both(g):
        low = gauss(lambda y: gauss(lambda x: g(x, y), 0.0, y / 2), 0.0, y1)
        high = gauss(lambda s: gauss(lambda x: g(x, c - s * s), 0.0, s) * 2 * s, 0.0, math.sqrt(c - y1))   # y = c − s²
        return low + high

    return (y1, c, both(lambda x, y: 1.0), both(lambda x, y: x * y))


def check(c=3.0):
    x1 = -1 + math.sqrt(1 + c)

    def orig(g):
        return gauss(lambda x: gauss(lambda y: g(x, y), 2 * x, c - x * x), 0.0, x1)

    return (2 * x1, c, orig(lambda x, y: 1.0), orig(lambda x, y: x * y))


ANSWER = solve()
