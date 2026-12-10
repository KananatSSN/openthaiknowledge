"""ข้อ 7 — ∫sin(a x + 1)sin(b x)dx (a = 7, b = 5) = ½∫(cos((a − b)x + 1) − cos((a + b)x + 1))dx
= sin(2x + 1)/4 − sin(12x + 1)/24 + C; basis (sin((a − b)x + 1), sin((a + b)x + 1)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on x ∈ [0.0, 1.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"a": 7.0, "b": 5.0}
ANSWER = (0.25, -1 / 24)
VARIANTS = [{"a": 3.0}, {"b": 2.0}, {"a": 4.0, "b": 1.0}]
TOL = 1e-7


def solve(a=7.0, b=5.0):
    return (1 / (2 * (a - b)), -1 / (2 * (a + b)))


def check(a=7.0, b=5.0):
    basis = [lambda x: math.sin((a - b) * x + 1), lambda x: math.sin((a + b) * x + 1)]
    return fit(lambda x: math.sin(a * x + 1) * math.sin(b * x), basis, 0.0, sample(0.0, 1.0, 16))
