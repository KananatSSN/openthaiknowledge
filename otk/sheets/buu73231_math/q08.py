"""ข้อ 8 — ∫(e^u + csc²u + u⁴ + c)du with u = 3x (c = 2018) = e^u − cot u + u⁵/5 + c u + C; basis in u (e^u, cot u, u⁵, u).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.5, 2.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 2018.0}
ANSWER = (1.0, -1.0, 0.2, 2018.0)
VARIANTS = [{"c": 0.0}, {"c": -5.0}, {"c": 1.0}]
TOL = 1e-7


def solve(c=2018.0):
    return (1.0, -1.0, 0.2, c)


def check(c=2018.0):
    basis = [math.exp, lambda u: 1 / math.tan(u), lambda u: u ** 5, lambda u: u]
    return fit(lambda x: math.exp(x) + 1 / math.sin(x) ** 2 + x ** 4 + c, basis, 1.0, sample(0.5, 2.0, 16))
