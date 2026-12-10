"""ข้อ 9 — ∫ (x² + 1)e^{ax} (a = 4) dx = e^{ax}(x²/a − 2x/a² + 2/a³ + 1/a) = e^{4x}(8x² − 4x + 9)/32 + C.

The answer is the coefficients on (x²e^{ax}, xe^{ax}, e^{ax}). ``check`` fits quadrature values of the integrand on that basis (buu73214 ``_anti``).
"""

import math

from otk.sheets.buu73214_math._anti import fit

PARAMS = {"a": 4.0}
VARIANTS = [{"a": 1.0}, {"a": 2.0}, {"a": -1.0}]
TOL = 1e-7


def solve(a=4.0):
    return (1 / a, -2 / a ** 2, 2 / a ** 3 + 1 / a)


def check(a=4.0):
    return fit(lambda x: (x * x + 1) * math.exp(a * x), [lambda x: x * x * math.exp(a * x), lambda x: x * math.exp(a * x), lambda x: math.exp(a * x)], 0.0, [0.0 + (1.0 - 0.0) * i / 10 for i in range(1, 11)])


ANSWER = solve()
