"""ข้อ 16 — ∫(x² − 2x + c)sin x dx (c = 3) = −(x² − 2x + c)cos x + (2x − 2)sin x + 2cos x + C;
basis (x²cos x, x cos x, cos x, x sin x, sin x) → (−1, 2, 2 − c, 2, −2).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [-1.5, 1.5]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 3.0}
ANSWER = (-1.0, 2.0, -1.0, 2.0, -2.0)
VARIANTS = [{"c": 0.0}, {"c": -2.0}, {"c": 7.0}]
TOL = 1e-7


def solve(c=3.0):
    return (-1.0, 2.0, 2 - c, 2.0, -2.0)


def check(c=3.0):
    basis = [lambda x: x * x * math.cos(x), lambda x: x * math.cos(x), math.cos, lambda x: x * math.sin(x), math.sin]
    return fit(lambda x: (x * x - 2 * x + c) * math.sin(x), basis, 0.0, sample(-1.5, 1.5, 16))
