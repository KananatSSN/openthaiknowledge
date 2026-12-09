"""ข้อ 3 — ∫b^{sec 3x} sec 3x tan 3x dx (b = 10) = b^{sec 3x}/(3 ln b) + C; basis (b^{sec 3x},).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on x ∈ [0.0, 0.4]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"b": 10.0}
ANSWER = (1 / (3 * math.log(10)),)
VARIANTS = [{"b": 2.0}, {"b": math.e}, {"b": 5.0}]
TOL = 1e-7


def solve(b=10.0):
    return (1 / (3 * math.log(b)),)


def check(b=10.0):
    basis = [lambda x: b ** (1 / math.cos(3 * x))]
    return fit(lambda x: b ** (1 / math.cos(3 * x)) * math.tan(3 * x) / math.cos(3 * x), basis, 0.0, sample(0.0, 0.4, 16))
