"""ข้อ 11 — ∫c/(x²(x + 4))dx (c = 16): c/(x²(x + 4)) = −(c/16)/x + (c/4)/x² + (c/16)/(x + 4), so
−(c/16)ln|x| − (c/4)/x + (c/16)ln|x + 4| = ln|(x + 4)/x| − 4/x + C; basis (ln x, 1/x, ln(x + 4)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on x ∈ [0.5, 3.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 16.0}
ANSWER = (-1.0, -4.0, 1.0)
VARIANTS = [{"c": 4.0}, {"c": -8.0}, {"c": 1.0}]
TOL = 1e-7


def solve(c=16.0):
    return (-c / 16, -c / 4, c / 16)


def check(c=16.0):
    basis = [math.log, lambda x: 1 / x, lambda x: math.log(x + 4)]
    return fit(lambda x: c / (x * x * (x + 4)), basis, 1.0, sample(0.5, 3.0, 16))
