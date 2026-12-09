"""ข้อ 4 — ∫ k(2x + 4)e^{x² + 4x} dx (k = 1) = k e^{x² + 4x} + C. The answer is k. ``check`` fits quadrature values
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 1.0}
ANSWER = 1.0
VARIANTS = [{"k": 3.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-8


def solve(k=1.0):
    return k


def check(k=1.0):
    def g(x):
        return math.exp(x * x + 4 * x)

    return fit(lambda x: k * (2 * x + 4) * g(x), [g], 0.0, sample(-0.5, 0.5, 10))[0]
