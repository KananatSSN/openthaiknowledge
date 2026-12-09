"""ข้อ 9 — ∫sin²(kx)dx (k = 5) = x/2 − sin(2kx)/(4k) + C; basis (x, sin 2kx).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on x ∈ [0.0, 1.5]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 5.0}
ANSWER = (0.5, -0.05)
VARIANTS = [{"k": 1.0}, {"k": 2.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=5.0):
    return (0.5, -1 / (4 * k))


def check(k=5.0):
    basis = [lambda x: x, lambda x: math.sin(2 * k * x)]
    return fit(lambda x: math.sin(k * x) ** 2, basis, 0.0, sample(0.0, 1.5, 16))
