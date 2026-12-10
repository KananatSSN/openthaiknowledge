"""ข้อ 10 — ∫tan³(kx)sec⁶(kx)dx (k = 4): u = tan kx, (1/k)∫u³(1 + u²)²du = tan⁴/(4k) + tan⁶/(3k) + tan⁸/(8k) + C; basis (tan⁴kx, tan⁶kx, tan⁸kx).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.0, 0.6 / k]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 4.0}
ANSWER = (1 / 16, 1 / 12, 1 / 32)
VARIANTS = [{"k": 1.0}, {"k": 2.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=4.0):
    return (1 / (4 * k), 1 / (3 * k), 1 / (8 * k))


def check(k=4.0):
    basis = [lambda x: math.tan(k * x) ** 4, lambda x: math.tan(k * x) ** 6, lambda x: math.tan(k * x) ** 8]
    return fit(lambda x: math.tan(k * x) ** 3 / math.cos(k * x) ** 6, basis, 0.0, sample(0.0, 0.6 / k, 16))
