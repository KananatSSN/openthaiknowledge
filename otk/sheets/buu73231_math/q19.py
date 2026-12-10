"""ข้อ 19 — ∫k/((x − 1)(x + 1))dx (k = 2) = (k/2)ln|x − 1| − (k/2)ln|x + 1| + C; basis (ln(x − 1), ln(x + 1)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [1.5, 4.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 2.0}
ANSWER = (1.0, -1.0)
VARIANTS = [{"k": 1.0}, {"k": -4.0}, {"k": 6.0}]
TOL = 1e-7


def solve(k=2.0):
    return (k / 2, -k / 2)


def check(k=2.0):
    basis = [lambda x: math.log(x - 1), lambda x: math.log(x + 1)]
    return fit(lambda x: k / ((x - 1) * (x + 1)), basis, 2.0, sample(1.5, 4.0, 16))
