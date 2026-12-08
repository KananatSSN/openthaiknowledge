"""ข้อ 7–8 — 1/((x − s)² − a²) = A₁/(x − a₁) + A₂/(x − a₂) (a = 2, s = 0): a₁, a₂ = s ± a and A₁, A₂ = 1/(2a), −1/(2a).

ข้อ 7: a₁ + a₂ = 2s = 0. ``check`` finds the poles with ``numpy.roots``.
"""

import numpy as np

PARAMS = {"a": 2.0, "shift": 0.0}
ANSWER = 0.0
VARIANTS = [{"shift": 1.0}, {"a": 3.0, "shift": -2.0}, {"shift": 0.5}]
TOL = 1e-9


def solve(a=2.0, shift=0.0):
    return (shift + a) + (shift - a)


def check(a=2.0, shift=0.0):
    return float(sum(np.roots([1.0, -2 * shift, shift * shift - a * a]).real))
