"""ข้อ 4 — ∫ (x³csc²x − kx³)/x³ (k = 4) dx = −cot x − kx = −cot x − 4x + C.

The answer is the coefficients on (cot x, x). ``check`` fits quadrature values of the integrand on that basis (buu73214 ``_anti``).
"""

import math

from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 4.0}
VARIANTS = [{"k": 0.0}, {"k": -2.0}, {"k": 1.0}]
TOL = 1e-7


def solve(k=4.0):
    return (-1.0, -k)


def check(k=4.0):
    return fit(lambda x: (x ** 3 / math.sin(x) ** 2 - k * x ** 3) / x ** 3, [lambda x: 1 / math.tan(x), lambda x: x], 0.3, [0.3 + (2.5 - 0.3) * i / 10 for i in range(1, 11)])


ANSWER = solve()
