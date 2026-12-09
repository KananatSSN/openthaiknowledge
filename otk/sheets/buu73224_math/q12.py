"""ข้อ 12 — ∫(x² + 3x + c)/((x − 1)(x² + 4))dx (c = 1): A = (4 + c)/5 on 1/(x − 1), and (Bx + C)/(x² + 4) with B = 1 − A,
C = 4A − c: ln|x − 1| + (3/2)arctan(x/2) + C; basis (ln(x − 1), arctan(x/2), ln(x² + 4)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on x ∈ [1.5, 4.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 1.0}
ANSWER = (1.0, 1.5, 0.0)
VARIANTS = [{"c": 6.0}, {"c": -4.0}, {"c": 0.0}]
TOL = 1e-7


def solve(c=1.0):
    return ((4 + c) / 5, (4 * (4 + c) / 5 - c) / 2, (1 - (4 + c) / 5) / 2)


def check(c=1.0):
    basis = [lambda x: math.log(x - 1), lambda x: math.atan(x / 2), lambda x: math.log(x * x + 4)]
    return fit(lambda x: (x * x + 3 * x + c) / ((x - 1) * (x * x + 4)), basis, 2.0, sample(1.5, 4.0, 16))
