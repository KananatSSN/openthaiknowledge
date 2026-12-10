"""ข้อ 20 — ∫(x² + b x + 1)/(x² + 1)²dx (b = 2) = ∫(1/(x² + 1) + b x/(x² + 1)²)dx = arctan x − (b/2)/(x² + 1) + C;
basis (arctan x, 1/(x² + 1)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [-2.0, 2.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"b": 2.0}
ANSWER = (1.0, -1.0)
VARIANTS = [{"b": 0.0}, {"b": -4.0}, {"b": 6.0}]
TOL = 1e-7


def solve(b=2.0):
    return (1.0, -b / 2)


def check(b=2.0):
    basis = [math.atan, lambda x: 1 / (x * x + 1)]
    return fit(lambda x: (x * x + b * x + 1) / (x * x + 1) ** 2, basis, 0.0, sample(-2.0, 2.0, 16))
