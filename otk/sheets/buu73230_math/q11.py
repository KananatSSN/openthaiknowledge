"""ข้อ 11 — ∫(e + sec²u + bᵘ + u + 1/u)du with u = √x (b = 2) = e u + tan u + bᵘ/ln b + u²/2 + ln u + C
= e√x + tan√x + 2^{√x}/ln 2 + x/2 + ln√x + C; basis in u (u, tan u, bᵘ, u², ln u).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.3, 1.4]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"b": 2.0}
ANSWER = (math.e, 1.0, 1 / math.log(2), 0.5, 1.0)
VARIANTS = [{"b": 3.0}, {"b": 10.0}, {"b": 0.5}]
TOL = 1e-7


def solve(b=2.0):
    return (math.e, 1.0, 1 / math.log(b), 0.5, 1.0)


def check(b=2.0):
    basis = [lambda u: u, math.tan, lambda u: b ** u, lambda u: u * u, math.log]
    return fit(lambda x: math.e + 1 / math.cos(x) ** 2 + b ** x + x + 1 / x, basis, 1.0, sample(0.3, 1.4, 16))
