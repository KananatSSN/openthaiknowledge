"""ข้อ 16 — ∫secᵐx tan³x dx (m = 3): u = sec x, ∫(u² − 1)u^{m−1}du = sec^{m+2}x/(m + 2) − secᵐx/m + C = sec⁵x/5 − sec³x/3 + C;
basis (sec^{m+2}x, secᵐx).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.0, 1.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"m": 3}
ANSWER = (0.2, -1 / 3)
VARIANTS = [{"m": 1}, {"m": 2}, {"m": 5}]
TOL = 1e-7


def solve(m=3):
    return (1 / (m + 2), -1 / m)


def check(m=3):
    basis = [lambda x: 1 / math.cos(x) ** (m + 2), lambda x: 1 / math.cos(x) ** m]
    return fit(lambda x: math.tan(x) ** 3 / math.cos(x) ** m, basis, 0.0, sample(0.0, 1.0, 16))
