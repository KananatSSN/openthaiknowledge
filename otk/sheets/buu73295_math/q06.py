"""ข้อ 6 — ∫ (3x + 2)e^{m(3x² + 4x + 1)} (m = 1) dx = e^{m(3x² + 4x + 1)}/(2m) = (1/2)e^{3x² + 4x + 1} + C.

The answer is the coefficients on (e^{m(3x² + 4x + 1)}). ``check`` fits quadrature values of the integrand on that basis (buu73214 ``_anti``).
"""

import math

from otk.sheets.buu73214_math._anti import fit

PARAMS = {"m": 1.0}
VARIANTS = [{"m": 2.0}, {"m": -1.0}, {"m": 0.5}]
TOL = 1e-7


def solve(m=1.0):
    return (1 / (2 * m),)


def check(m=1.0):
    return fit(lambda x: (3 * x + 2) * math.exp(m * (3 * x * x + 4 * x + 1)), [lambda x: math.exp(m * (3 * x * x + 4 * x + 1))], -0.5, [-0.5 + (0.3 - -0.5) * i / 10 for i in range(1, 11)])


ANSWER = solve()
