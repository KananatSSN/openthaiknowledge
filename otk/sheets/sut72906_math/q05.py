"""ข้อ 5 — ∫₀^∞ e^{−kx} dx (k = 2) = 1/k = 1/2. The check stops at 60/k, where the tail is below e^{−60}.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 2.0}
ANSWER = 0.5
VARIANTS = [{"k": 1.0}, {"k": 4.0}, {"k": 0.5}]
TOL = 1e-9


def solve(k=2.0):
    return 1 / k


def check(k=2.0):
    return sum(gauss(lambda x: math.exp(-k * x), j / k, (j + 1) / k) for j in range(60))
