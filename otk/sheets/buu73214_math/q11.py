"""ข้อ 11 — ∫ (c₂x² + c₁x + c₀) sin x dx ((1, 1, 1)): repeated parts gives −p cos x + p′ sin x + p″ cos x, so
−(x² + x + 1)cos x + (2x + 1) sin x + 2 cos x + C.

The answer is the coefficients on (x² cos x, x cos x, cos x, x sin x, sin x): (−c₂, −c₁, 2c₂ − c₀, 2c₂, c₁) = (−1, −1, 1, 2, 1).
``check`` fits quadrature values (``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample

from ._anti import fit

PARAMS = {"c2": 1.0, "c1": 1.0, "c0": 1.0}
ANSWER = (-1.0, -1.0, 1.0, 2.0, 1.0)
VARIANTS = [{"c2": 3.0}, {"c1": 0.0}, {"c0": -2.0, "c2": 0.5}]
TOL = 1e-7
NOTE = ("The transcriber's answer ends in + cos x; differentiating shows the term is + 2 cos x "
        "(p″ cos x with p″ = 2), which the recorded answer uses.")


def solve(c2=1.0, c1=1.0, c0=1.0):
    return (-c2, -c1, 2 * c2 - c0, 2 * c2, c1)


def check(c2=1.0, c1=1.0, c0=1.0):
    basis = [lambda x: x * x * math.cos(x), lambda x: x * math.cos(x), math.cos, lambda x: x * math.sin(x), math.sin]
    return fit(lambda x: (c2 * x * x + c1 * x + c0) * math.sin(x), basis, 0.0, sample(0.2, 3.0, 16))
