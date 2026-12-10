"""ข้อ 6 — ∫ln(kx)dx (k = 2) = x ln(kx) − x + C; basis (x ln kx, x).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.5, 3.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 2.0}
ANSWER = (1.0, -1.0)
VARIANTS = [{"k": 1.0}, {"k": 5.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=2.0):
    return (1.0, -1.0)


def check(k=2.0):
    basis = [lambda x: x * math.log(k * x), lambda x: x]
    return fit(lambda x: math.log(k * x), basis, 1.0, sample(0.5, 3.0, 16))
