"""ข้อ 31 — ∫₀^c ∫₀^{eˣ} ∫₀^{ln z} eʸ dy dz dx (c = ln 2) = e^{2c}/4 − e^c + 3/4 = −1/4.

``check`` integrates all three layers with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss3

PARAMS = {"c": math.log(2)}
ANSWER = -0.25
VARIANTS = [{"c": 1.0}, {"c": 0.5}, {"c": math.log(3)}]
TOL = 1e-6


def solve(c=math.log(2)):
    return math.exp(2 * c) / 4 - math.exp(c) + 0.75


def check(c=math.log(2)):
    return gauss3(lambda x, z, y: math.exp(y), 0.0, c, lambda x: 0.0, lambda x: math.exp(x),
                  lambda x, z: 0.0, lambda x, z: math.log(z), n=40)
