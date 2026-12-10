"""ข้อ 7 — ∫x²cos(kx)dx (k = 2) = x² sin(kx)/k + 2x cos(kx)/k² − 2 sin(kx)/k³ + C = (x²/2)sin 2x + (x/2)cos 2x − (1/4)sin 2x + C;
basis (x² sin kx, x cos kx, sin kx).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [-1.5, 1.5]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 2.0}
ANSWER = (0.5, 0.5, -0.25)
VARIANTS = [{"k": 1.0}, {"k": 3.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=2.0):
    return (1 / k, 2 / k ** 2, -2 / k ** 3)


def check(k=2.0):
    basis = [lambda x: x * x * math.sin(k * x), lambda x: x * math.cos(k * x), lambda x: math.sin(k * x)]
    return fit(lambda x: x * x * math.cos(k * x), basis, 0.0, sample(-1.5, 1.5, 16))
