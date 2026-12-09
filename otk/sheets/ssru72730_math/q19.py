"""ข้อ 5.2 (digest 19) — √(2x + 1) ≈ 1 + x − x²/2 + x³/2 (Maclaurin, degree 3); √1.1 is x = 0.05: 1.0488125.

The answer is the estimate. ``check`` takes the Maclaurin coefficients by the Cauchy integral and evaluates the cubic.
"""

import cmath

from otk.sheets.buu73246_math._conv import taylor

PARAMS = {"x": 0.05}
ANSWER = 1.0488125
VARIANTS = [{"x": 0.1}, {"x": -0.05}, {"x": 0.02}]
TOL = 1e-10


def solve(x=0.05):
    return 1 + x - x * x / 2 + x ** 3 / 2


def check(x=0.05):
    c = taylor(lambda z: cmath.sqrt(2 * z + 1), 0.0, 4, rho=0.2)
    return sum(ck * x ** k for k, ck in enumerate(c))
