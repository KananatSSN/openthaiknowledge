"""ข้อ 8 — ∫ k(3x² + 2x)/(x³ + x² + 2) (k = 2: (6x² + 4x)/(x³ + x² + 2)) dx = k ln|x³ + x² + 2| = 2 ln|x³ + x² + 2| + C.

The answer is the coefficients on (ln(x³ + x² + 2)). ``check`` fits quadrature values of the integrand on that basis (buu73214 ``_anti``).
"""

import math

from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 2.0}
VARIANTS = [{"k": 1.0}, {"k": -3.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=2.0):
    return (k,)


def check(k=2.0):
    return fit(lambda x: k * (3 * x * x + 2 * x) / (x ** 3 + x * x + 2), [lambda x: math.log(x ** 3 + x * x + 2)], 0.0, [0.0 + (2.0 - 0.0) * i / 10 for i in range(1, 11)])


ANSWER = solve()
