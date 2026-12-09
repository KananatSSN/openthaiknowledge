"""ข้อ 15 — ∫(2x² + 3x + 4)cos kx dx (k = 5): by parts twice,
(2x² + 3x + 4)(sin kx)/k + (4x + 3)(cos kx)/k² − 4(sin kx)/k³ + C.

The answer is the coefficients on (x² sin kx, x sin kx, sin kx, x cos kx, cos kx) = (2/k, 3/k, 4/k − 4/k³, 4/k², 3/k²).
``check`` fits quadrature values (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 5.0}
ANSWER = (0.4, 0.6, 0.8 - 4 / 125, 4 / 25, 3 / 25)
VARIANTS = [{"k": 1.0}, {"k": 2.0}, {"k": 3.0}]
TOL = 1e-7


def solve(k=5.0):
    return (2 / k, 3 / k, 4 / k - 4 / k ** 3, 4 / k ** 2, 3 / k ** 2)


def check(k=5.0):
    basis = [lambda x: x * x * math.sin(k * x), lambda x: x * math.sin(k * x), lambda x: math.sin(k * x),
             lambda x: x * math.cos(k * x), lambda x: math.cos(k * x)]
    return fit(lambda x: (2 * x * x + 3 * x + 4) * math.cos(k * x), basis, 0.0, sample(-1.5, 1.5, 20))
