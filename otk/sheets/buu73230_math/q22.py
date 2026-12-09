"""ข้อ 22 — ∫x/((x − h)² + 1)dx (h = 1) = ½ln((x − h)² + 1) + h·arctan(x − h) + C; basis (ln((x − h)² + 1), arctan(x − h)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [-2.0, 3.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"h": 1.0}
ANSWER = (0.5, 1.0)
VARIANTS = [{"h": 0.0}, {"h": -2.0}, {"h": 3.0}]
TOL = 1e-7


def solve(h=1.0):
    return (0.5, h)


def check(h=1.0):
    basis = [lambda x: math.log((x - h) ** 2 + 1), lambda x: math.atan(x - h)]
    return fit(lambda x: x / ((x - h) ** 2 + 1), basis, 0.0, sample(-2.0, 3.0, 16))
