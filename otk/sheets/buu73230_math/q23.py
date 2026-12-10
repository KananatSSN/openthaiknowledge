"""ข้อ 23 — ∫(x + c)/((x + 2)(x − 1))dx (c = 5) = ((1 + c)/3)ln|x − 1| + ((c − 2)/(−3))ln|x + 2| = 2ln|x − 1| − ln|x + 2| + C;
basis (ln(x − 1), ln(x + 2)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [1.5, 4.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 5.0}
ANSWER = (2.0, -1.0)
VARIANTS = [{"c": 0.0}, {"c": -1.0}, {"c": 2.0}]
TOL = 1e-7


def solve(c=5.0):
    return ((1 + c) / 3, (2 - c) / 3)


def check(c=5.0):
    basis = [lambda x: math.log(x - 1), lambda x: math.log(x + 2)]
    return fit(lambda x: (x + c) / ((x + 2) * (x - 1)), basis, 2.0, sample(1.5, 4.0, 16))
