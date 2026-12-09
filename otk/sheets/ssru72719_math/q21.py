"""ข้อ 2.10 (digest 21) — ∫ √(4x² + 1)/x² dx = 2 ln(2x + √(4x² + 1)) − √(4x² + 1)/x + C.

The answer is the coefficients on (ln(2x + √(4x² + 1)), √(4x² + 1)/x). ``check`` fits quadrature values of the integrand on that basis (buu73214 ``_anti``).
"""

import math

from otk.sheets.buu73214_math._anti import fit

PARAMS = {"m": 4.0}
VARIANTS = [{"m": 1.0}, {"m": 9.0}, {"m": 2.0}]
TOL = 1e-7


def solve(m=4.0):
    return (math.sqrt(m), -1.0)


def check(m=4.0):
    return fit(lambda x: math.sqrt(m * x * x + 1) / x ** 2, [lambda x: math.log(math.sqrt(m) * x + math.sqrt(m * x * x + 1)), lambda x: math.sqrt(m * x * x + 1) / x], 0.5, [0.5 + (3.0 - 0.5) * i / 12 for i in range(1, 13)])


ANSWER = solve()
