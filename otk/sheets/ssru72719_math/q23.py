"""ข้อ 9 (digest 23) — the region under y = x²/2 + 1 and y = −2x + c (c = 7), above y = 1, rotated about the y-axis: the curves meet
at x₁ = 2, the line meets y = 1 at x₂ = (c − 1)/2 = 3; by shells 2π[∫₀^{x₁}x·x²/2 dx + ∫_{x₁}^{x₂}x(c − 1 − 2x)dx] = 2π(2 + 7/3) = 26π/3.

The answer is the volume. ``check`` uses washers in y with Gauss quadrature (y = 1 + s² on the parabola part to smooth the root).
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 7.0}
ANSWER = 26 * math.pi / 3
VARIANTS = [{"c": 5.0}, {"c": 9.0}, {"c": 4.0}]
TOL = 1e-9
NOTE = "The graph the item also asks for is not recorded."


def solve(c=7.0):
    x1 = -2 + math.sqrt(4 - 2 * (1 - c))                 # x²/2 + 1 = −2x + c
    x2 = (c - 1) / 2

    def G(x):                                            # ∫x(c − 1 − 2x)dx
        return (c - 1) * x * x / 2 - 2 * x ** 3 / 3

    return 2 * math.pi * (x1 ** 4 / 8 + G(x2) - G(x1))


def check(c=7.0):
    x1 = -2 + math.sqrt(4 - 2 * (1 - c))
    y1 = x1 * x1 / 2 + 1
    # at height y the region spans x from √(2(y − 1)) (parabola) to (c − y)/2 (line); y − 1 = s²
    return gauss(lambda s: math.pi * (((c - 1 - s * s) / 2) ** 2 - 2 * s * s) * 2 * s, 0.0, math.sqrt(y1 - 1))
