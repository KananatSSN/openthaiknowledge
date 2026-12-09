"""ข้อ 6 — ∫ x cos^{−p}(x² + 1) sin(x² + 1) dx (p = 2/3): u = cos(x² + 1), du = −2x sin(x² + 1)dx, so
−½∫u^{−p}du = −u^{1−p}/(2(1 − p)) + C = −(3/2)cos^{1/3}(x² + 1) + C.

The answer is the coefficient −1/(2(1 − p)) = −3/2 on cos^{1−p}(x² + 1). ``check`` fits quadrature values on x ∈ [0, 0.7]
(where cos(x² + 1) > 0) (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"p": 2 / 3}
ANSWER = -1.5
VARIANTS = [{"p": 0.5}, {"p": 1 / 3}, {"p": 2.0}]
TOL = 1e-8


def solve(p=2 / 3):
    return -1 / (2 * (1 - p))


def check(p=2 / 3):
    def u(x):
        return math.cos(x * x + 1)

    return fit(lambda x: x * u(x) ** -p * math.sin(x * x + 1), [lambda x: u(x) ** (1 - p)], 0.0, sample(0.1, 0.7, 10))[0]
