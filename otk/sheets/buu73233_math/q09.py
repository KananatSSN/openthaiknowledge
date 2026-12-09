"""ข้อ 9 — ∫⟨sin kt, 1/(t + 2), eᵗ + 2t⟩dt (k = 2) = ⟨−cos(kt)/k, ln|t + 2|, eᵗ + t²⟩ + C.

The answer is the coefficients on (cos kt; ln(t + 2); eᵗ, t²). ``check`` fits quadrature values of each component (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 2.0}
ANSWER = (-0.5, 1.0, 1.0, 1.0)
VARIANTS = [{"k": 1.0}, {"k": 3.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=2.0):
    return (-1 / k, 1.0, 1.0, 1.0)


def check(k=2.0):
    ts = sample(0.0, 2.0, 12)
    a = fit(lambda t: math.sin(k * t), [lambda t: math.cos(k * t)], 0.0, ts)
    b = fit(lambda t: 1 / (t + 2), [lambda t: math.log(t + 2)], 0.0, ts)
    c = fit(lambda t: math.exp(t) + 2 * t, [math.exp, lambda t: t * t], 0.0, ts)
    return tuple(a) + tuple(b) + tuple(c)
