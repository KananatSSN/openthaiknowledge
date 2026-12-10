"""ข้อ 11 — ∫(1 − sin x)/(c + x + cos x)dx (c = 3) = ln|c + x + cos x| + C; basis (ln(c + x + cos x),).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.0, 3.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 3.0}
ANSWER = (1.0,)
VARIANTS = [{"c": 5.0}, {"c": 2.0}, {"c": 10.0}]
TOL = 1e-7


def solve(c=3.0):
    return (1.0,)


def check(c=3.0):
    basis = [lambda x: math.log(c + x + math.cos(x))]
    return fit(lambda x: (1 - math.sin(x)) / (c + x + math.cos(x)), basis, 0.0, sample(0.0, 3.0, 16))
