"""ข้อ 9 — ∫sin³(kx)cos⁴(kx)dx (k = 2): u = cos kx, −(1/k)∫(1 − u²)u⁴du = −cos⁵(kx)/(5k) + cos⁷(kx)/(7k) + C; basis (cos⁵kx, cos⁷kx).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.0, 1.2]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 2.0}
ANSWER = (-0.1, 1 / 14)
VARIANTS = [{"k": 1.0}, {"k": 3.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=2.0):
    return (-1 / (5 * k), 1 / (7 * k))


def check(k=2.0):
    basis = [lambda x: math.cos(k * x) ** 5, lambda x: math.cos(k * x) ** 7]
    return fit(lambda x: math.sin(k * x) ** 3 * math.cos(k * x) ** 4, basis, 0.0, sample(0.0, 1.2, 16))
