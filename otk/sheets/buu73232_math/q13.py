"""ข้อ 13 — ∫(6x² − x + c)/((x − 1)(x² + 4))dx (c = 20): A = (5 + c)/5 on 1/(x − 1); (Bx + C)/(x² + 4) with B = 6 − A, C = 4A − c:
5ln|x − 1| + ½ln(x² + 4) + C; basis (ln(x − 1), ln(x² + 4), arctan(x/2)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [1.5, 4.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 20.0}
ANSWER = (5.0, 0.5, 0.0)
VARIANTS = [{"c": 0.0}, {"c": 10.0}, {"c": -5.0}]
TOL = 1e-7


def solve(c=20.0):
    return ((5 + c) / 5, (6 - (5 + c) / 5) / 2, (4 * (5 + c) / 5 - c) / 2)


def check(c=20.0):
    basis = [lambda x: math.log(x - 1), lambda x: math.log(x * x + 4), lambda x: math.atan(x / 2)]
    return fit(lambda x: (6 * x * x - x + c) / ((x - 1) * (x * x + 4)), basis, 2.0, sample(1.5, 4.0, 16))
