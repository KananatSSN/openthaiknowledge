"""ข้อ 4 — ∫cos x (c + sin x)^{1/3}dx (c = 2) = (3/4)(c + sin x)^{4/3} + C; basis ((c + sin x)^{4/3},).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [-1.0, 2.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 2.0}
ANSWER = (0.75,)
VARIANTS = [{"c": 1.5}, {"c": 5.0}, {"c": 10.0}]
TOL = 1e-7


def solve(c=2.0):
    return (0.75,)


def check(c=2.0):
    basis = [lambda x: (c + math.sin(x)) ** (4 / 3)]
    return fit(lambda x: math.cos(x) * (c + math.sin(x)) ** (1 / 3), basis, 0.0, sample(-1.0, 2.0, 16))
