"""ข้อ 14 — ∫ tan²(kx) dx = tan(kx)/k − x + c (k = 1): tan x − x + c. The answer is the coefficients of
(tan kx, x): (1/k, −1). ``check`` fits ∫₀ᵗ tan²(kx) dx (Gauss–Legendre) at sample t.
"""

import math

from otk.sheets._shared.calculus import gauss, project

PARAMS = {"k": 1.0}
ANSWER = (1.0, -1.0)
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": 3.0}]
TOL = 1e-8


def solve(k=1.0):
    return (1 / k, -1.0)


def check(k=1.0):
    ts = [0.1 * j / k for j in range(1, 8)]
    vals = [gauss(lambda x: math.tan(k * x) ** 2, 0.0, t) for t in ts]
    return project(ts, vals, [lambda t: math.tan(k * t), lambda t: t])
