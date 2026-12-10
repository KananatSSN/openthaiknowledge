"""ข้อ 4 — ∫eˣ/(c + eˣ)dx (c = 1) = ln(c + eˣ) + C; basis (ln(c + eˣ),).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on x ∈ [-2.0, 2.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 1.0}
ANSWER = (1.0,)
VARIANTS = [{"c": 3.0}, {"c": 0.2}, {"c": 10.0}]
TOL = 1e-7


def solve(c=1.0):
    return (1.0,)


def check(c=1.0):
    basis = [lambda x: math.log(c + math.exp(x))]
    return fit(lambda x: math.exp(x) / (c + math.exp(x)), basis, 0.0, sample(-2.0, 2.0, 16))
