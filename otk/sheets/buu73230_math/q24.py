"""ข้อ 24 — ∫(x² − 2x + 3)/((x − 1)²(x² + 1))dx = −ln|x − 1| − 1/(x − 1) + ½ln(x² + 1) + arctan x + C;
basis (ln(x − 1), 1/(x − 1), ln(x² + 1), arctan x). The parameter k scales the integrand.

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [1.5, 4.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 1.0}
ANSWER = (-1.0, -1.0, 0.5, 1.0)
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=1.0):
    return (-k, -k, k / 2, k)


def check(k=1.0):
    basis = [lambda x: math.log(x - 1), lambda x: 1 / (x - 1), lambda x: math.log(x * x + 1), math.atan]
    return fit(lambda x: k * (x * x - 2 * x + 3) / ((x - 1) ** 2 * (x * x + 1)), basis, 2.0, sample(1.5, 4.0, 16))
