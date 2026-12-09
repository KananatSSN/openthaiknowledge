"""ข้อ 12 — ∫(x² + c)/(x + 1)dx (c = 4) = x²/2 − x + (1 + c)ln|x + 1| + C; basis (x², x, ln(x + 1)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.0, 3.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 4.0}
ANSWER = (0.5, -1.0, 5.0)
VARIANTS = [{"c": 0.0}, {"c": -1.0}, {"c": 9.0}]
TOL = 1e-7


def solve(c=4.0):
    return (0.5, -1.0, 1 + c)


def check(c=4.0):
    basis = [lambda x: x * x, lambda x: x, lambda x: math.log(x + 1)]
    return fit(lambda x: (x * x + c) / (x + 1), basis, 0.0, sample(0.0, 3.0, 16))
