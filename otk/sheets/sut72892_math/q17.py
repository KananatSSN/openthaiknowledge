"""ข้อ 17 — ∫_{−∞}^u x² e^{x³} dx (u = 0) = e^{u³}/3 = 1/3. The check stops at −6, where e^{x³} < e^{−200}.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": 0.0}
ANSWER = 1 / 3
VARIANTS = [{"u": 1.0}, {"u": -1.0}, {"u": 0.5}]
TOL = 1e-9


def solve(u=0.0):
    return math.exp(u ** 3) / 3


def check(u=0.0):
    return gauss(lambda x: x * x * math.exp(x ** 3), -6.0, u, n=200)
