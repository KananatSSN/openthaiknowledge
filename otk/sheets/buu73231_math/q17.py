"""ข้อ 17 — ∫sin³(kx)cos²(kx)dx (k = 4): u = cos kx, −(1/k)∫(1 − u²)u²du = cos⁵(kx)/(5k) − cos³(kx)/(3k) + C; basis (cos⁵kx, cos³kx).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.0, 0.7]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 4.0}
ANSWER = (0.05, -1 / 12)
VARIANTS = [{"k": 1.0}, {"k": 2.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=4.0):
    return (1 / (5 * k), -1 / (3 * k))


def check(k=4.0):
    basis = [lambda x: math.cos(k * x) ** 5, lambda x: math.cos(k * x) ** 3]
    return fit(lambda x: math.sin(k * x) ** 3 * math.cos(k * x) ** 2, basis, 0.0, sample(0.0, 0.7, 16))
