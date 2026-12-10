"""ข้อ 10 — หมุนรอบแกน x: washers π∫(top² − bottom²) = π[∫₋₃⁰((3 − 2x)² − x⁴)dx + ∫₀^{3/2}(3 − 2x)²dx]
= π(117 − 243/5 + 9/2) = 729π/10.

The answer is 729π/10. ``solve`` uses antiderivatives of the polynomials; ``check`` Gauss quadrature (``_region``).
"""

import math

from otk.sheets._shared.calculus import gauss

from ._region import meet, pieces, top

PARAMS = {"m": 2.0, "b": 3.0}
ANSWER = 729 * math.pi / 10
VARIANTS = [{"m": 1.0, "b": 2.0}, {"b": 8.0}, {"m": 3.0, "b": 4.0}]
TOL = 1e-9


def solve(m=2.0, b=3.0):
    x0, x1 = meet(m, b), b / m

    def sq(x):  # ∫ (b − m x)² dx
        return -(b - m * x) ** 3 / (3 * m)

    return math.pi * ((sq(0.0) - sq(x0)) - (0.0 - x0 ** 5 / 5) + (sq(x1) - sq(0.0)))


def check(m=2.0, b=3.0):
    return math.pi * sum(gauss(lambda x, lo=lo: top(m, b, x) ** 2 - lo(x) ** 2, a, c) for a, c, lo in pieces(m, b))
