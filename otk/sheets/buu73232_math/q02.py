"""ข้อ 2 — ∫(√u + c/u³ + π/u)du with u = 2x (c = 5) = (2/3)u^{3/2} − (c/2)u^{−2} + π ln u + C; basis in u (u^{3/2}, u^{−2}, ln u).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.5, 3.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 5.0}
ANSWER = (2 / 3, -2.5, math.pi)
VARIANTS = [{"c": 0.0}, {"c": -2.0}, {"c": 1.0}]
TOL = 1e-7


def solve(c=5.0):
    return (2 / 3, -c / 2, math.pi)


def check(c=5.0):
    basis = [lambda u: u ** 1.5, lambda u: u ** -2, math.log]
    return fit(lambda x: math.sqrt(x) + c / x ** 3 + math.pi / x, basis, 1.0, sample(0.5, 3.0, 16))
