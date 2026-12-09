"""ข้อ 14 — ∫(8x + b)/(4x² + 9)dx (b = 2) = ln(4x² + 9) + (b/6)arctan(2x/3) + C; basis (ln(4x² + 9), arctan(2x/3)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [-2.0, 3.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"b": 2.0}
ANSWER = (1.0, 1 / 3)
VARIANTS = [{"b": 0.0}, {"b": -6.0}, {"b": 12.0}]
TOL = 1e-7


def solve(b=2.0):
    return (1.0, b / 6)


def check(b=2.0):
    basis = [lambda x: math.log(4 * x * x + 9), lambda x: math.atan(2 * x / 3)]
    return fit(lambda x: (8 * x + b) / (4 * x * x + 9), basis, 0.0, sample(-2.0, 3.0, 16))
