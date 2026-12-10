"""ข้อ 1.8 — ∫_{−c}^{c} sin x cos x dx = 0 (c = π): the integrand is odd.

The answer is 0. ``check`` integrates by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": math.pi}
ANSWER = 0.0
VARIANTS = [{"c": 1.0}, {"c": 2.5}, {"c": 10.0}]
TOL = 1e-10


def solve(c=math.pi):
    return 0.0


def check(c=math.pi):
    return gauss(lambda x: math.sin(x) * math.cos(x), -c, c)
