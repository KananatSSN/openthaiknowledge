"""ข้อ 5 — ∫(x³ − m x) ln x dx (m = 1) = (x⁴/4 − m x²/2) ln x − x⁴/16 + m x²/4 + C.

The answer is the coefficients on (x⁴ ln x, x² ln x, x⁴, x²): (1/4, −m/2, −1/16, m/4). ``check`` fits quadrature values
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"m": 1.0}
ANSWER = (0.25, -0.5, -1 / 16, 0.25)
VARIANTS = [{"m": 4.0}, {"m": -2.0}, {"m": 0.0}]
TOL = 1e-8


def solve(m=1.0):
    return (0.25, -m / 2, -1 / 16, m / 4)


def check(m=1.0):
    basis = [lambda x: x ** 4 * math.log(x), lambda x: x * x * math.log(x), lambda x: x ** 4, lambda x: x * x]
    return fit(lambda x: (x ** 3 - m * x) * math.log(x), basis, 1.0, sample(0.5, 2.5, 14))
