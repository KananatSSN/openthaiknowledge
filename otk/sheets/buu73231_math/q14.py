"""ข้อ 14 — ∫x² sin(kx)dx (k = 3) = −x²cos(kx)/k + 2x sin(kx)/k² + 2cos(kx)/k³ + C; basis (x²cos kx, x sin kx, cos kx).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [-1.5, 1.5]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 3.0}
ANSWER = (-1 / 3, 2 / 9, 2 / 27)
VARIANTS = [{"k": 1.0}, {"k": 2.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=3.0):
    return (-1 / k, 2 / k ** 2, 2 / k ** 3)


def check(k=3.0):
    basis = [lambda x: x * x * math.cos(k * x), lambda x: x * math.sin(k * x), lambda x: math.cos(k * x)]
    return fit(lambda x: x * x * math.sin(k * x), basis, 0.0, sample(-1.5, 1.5, 16))
