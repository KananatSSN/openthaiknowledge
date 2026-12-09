"""ข้อ 8 — ∫cos²(x/k)dx (k = 2) = x/2 + (k/4)sin(2x/k) + C = x/2 + (sin x)/2 + C; basis (x, sin(2x/k)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.0, 3.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 2.0}
ANSWER = (0.5, 0.5)
VARIANTS = [{"k": 1.0}, {"k": 4.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=2.0):
    return (0.5, k / 4)


def check(k=2.0):
    basis = [lambda x: x, lambda x: math.sin(2 * x / k)]
    return fit(lambda x: math.cos(x / k) ** 2, basis, 0.0, sample(0.0, 3.0, 16))
