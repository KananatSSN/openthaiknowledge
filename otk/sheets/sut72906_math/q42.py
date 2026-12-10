"""ข้อ 42 — f_yyxyy ของ e^{x²y} ที่ (1, 1): ∂⁴_y f = x⁸ e^{x²y}, then ∂_x gives (8x⁷ + 2x⁹y)e^{x²y} = 10e.

``check`` takes ∂⁴_y by the Cauchy integral on a circle in complex y, then ∂_x by a central difference.
"""

import cmath
import math

PARAMS = {"x0": 1.0, "y0": 1.0}
ANSWER = 10 * math.e
VARIANTS = [{"x0": 0.5}, {"y0": 0.0}, {"x0": 1.2, "y0": -0.5}]
TOL = 1e-6


def solve(x0=1.0, y0=1.0):
    return (8 * x0 ** 7 + 2 * x0 ** 9 * y0) * math.exp(x0 * x0 * y0)


def _d4y(x, y0, rho=0.5, m=128):
    total = sum(cmath.exp(x * x * (y0 + rho * cmath.exp(2j * math.pi * j / m))) * cmath.exp(-8j * math.pi * j / m) for j in range(m))
    return (total / m / rho ** 4).real * math.factorial(4)


def check(x0=1.0, y0=1.0):
    h = 1e-5
    return (_d4y(x0 + h, y0) - _d4y(x0 - h, y0)) / (2 * h)
