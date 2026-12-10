"""ข้อ 18 — ∫√(a² − x²)dx (a = 2) = (x/2)√(a² − x²) + (a²/2)arcsin(x/a) + C; basis (x√(a² − x²), arcsin(x/a)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [-0.9 * a, 0.9 * a]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"a": 2.0}
ANSWER = (0.5, 2.0)
VARIANTS = [{"a": 1.0}, {"a": 3.0}, {"a": 0.5}]
TOL = 1e-7


def solve(a=2.0):
    return (0.5, a * a / 2)


def check(a=2.0):
    basis = [lambda x: x * math.sqrt(a * a - x * x), lambda x: math.asin(x / a)]
    return fit(lambda x: math.sqrt(a * a - x * x), basis, 0.0, sample(-0.9 * a, 0.9 * a, 16))
