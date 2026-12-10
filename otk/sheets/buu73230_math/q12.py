"""ข้อ 12 — ∫(x² + 2x + 2)/√(x³ + 3x² + 6x + c)dx (c = 4): u = x³ + 3x² + 6x + c, du = 3(x² + 2x + 2)dx, so (2/3)√u + C; basis (√u,).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.0, 2.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 4.0}
ANSWER = (2 / 3,)
VARIANTS = [{"c": 10.0}, {"c": 1.0}, {"c": 20.0}]
TOL = 1e-7


def solve(c=4.0):
    return (2 / 3,)


def check(c=4.0):
    basis = [lambda x: math.sqrt(x ** 3 + 3 * x * x + 6 * x + c)]
    return fit(lambda x: (x * x + 2 * x + 2) / math.sqrt(x ** 3 + 3 * x * x + 6 * x + c), basis, 0.0, sample(0.0, 2.0, 16))
