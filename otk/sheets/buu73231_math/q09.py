"""ข้อ 9 — ∫b^{ln x}/x dx (b = 3) = b^{ln x}/ln b + C; basis (b^{ln x},).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.5, 3.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"b": 3.0}
ANSWER = (1 / math.log(3),)
VARIANTS = [{"b": 2.0}, {"b": 10.0}, {"b": 0.5}]
TOL = 1e-7


def solve(b=3.0):
    return (1 / math.log(b),)


def check(b=3.0):
    basis = [lambda x: b ** math.log(x)]
    return fit(lambda x: b ** math.log(x) / x, basis, 1.0, sample(0.5, 3.0, 16))
