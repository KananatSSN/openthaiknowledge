"""ข้อ 12 — ∫1/(x²√(a² − x²))dx (a = 5) = −√(a² − x²)/(a²x) + C; basis (√(a² − x²)/x,).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.2 * a, 0.9 * a]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"a": 5.0}
ANSWER = (-1 / 25,)
VARIANTS = [{"a": 1.0}, {"a": 2.0}, {"a": 3.0}]
TOL = 1e-7


def solve(a=5.0):
    return (-1 / (a * a),)


def check(a=5.0):
    basis = [lambda x: math.sqrt(a * a - x * x) / x]
    return fit(lambda x: 1 / (x * x * math.sqrt(a * a - x * x)), basis, 0.5 * a, sample(0.2 * a, 0.9 * a, 16))
