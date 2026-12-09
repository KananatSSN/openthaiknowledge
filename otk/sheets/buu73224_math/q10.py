"""ข้อ 10 — ∫tan⁵x/sec³x dx = ∫(1 − cos²x)² sin x/cos²x dx; u = cos x: −∫(u^{−2} − 2 + u²)du = sec x + 2cos x − cos³x/3 + C;
basis (cos³x, cos x, sec x). The parameter k scales the integrand.

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on x ∈ [0.0, 1.2]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 1.0}
ANSWER = (-1 / 3, 2.0, 1.0)
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=1.0):
    return (-k / 3, 2 * k, k)


def check(k=1.0):
    basis = [lambda x: math.cos(x) ** 3, math.cos, lambda x: 1 / math.cos(x)]
    return fit(lambda x: k * math.tan(x) ** 5 * math.cos(x) ** 3, basis, 0.0, sample(0.0, 1.2, 16))
