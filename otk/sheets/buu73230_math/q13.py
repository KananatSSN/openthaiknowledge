"""ข้อ 13 — ∫e^{sinh kx}cosh kx dx (k = 2) = e^{sinh kx}/k + C; basis (e^{sinh kx},).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [-0.5, 0.6]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 2.0}
ANSWER = (0.5,)
VARIANTS = [{"k": 1.0}, {"k": 3.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=2.0):
    return (1 / k,)


def check(k=2.0):
    basis = [lambda x: math.exp(math.sinh(k * x))]
    return fit(lambda x: math.exp(math.sinh(k * x)) * math.cosh(k * x), basis, 0.0, sample(-0.5, 0.6, 16))
