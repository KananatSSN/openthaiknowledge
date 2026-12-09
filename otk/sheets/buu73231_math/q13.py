"""ข้อ 13 — ∫k x ln x dx (k = 2) = (k/2)x² ln x − (k/4)x² + C; basis (x² ln x, x²).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.5, 2.5]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 2.0}
ANSWER = (1.0, -0.5)
VARIANTS = [{"k": 1.0}, {"k": -4.0}, {"k": 3.0}]
TOL = 1e-7


def solve(k=2.0):
    return (k / 2, -k / 4)


def check(k=2.0):
    basis = [lambda x: x * x * math.log(x), lambda x: x * x]
    return fit(lambda x: k * x * math.log(x), basis, 1.0, sample(0.5, 2.5, 16))
