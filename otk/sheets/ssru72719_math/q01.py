"""ข้อ 1.1 — F = xe^{kx} (k = 1) is an antiderivative of f, so f = F′ = (1 + kx)e^{kx}: f(1) = 2e.

The answer is f(1). ``check`` differences F numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 1.0}
ANSWER = 2 * math.e
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-8


def solve(k=1.0):
    return (1 + k) * math.exp(k)


def check(k=1.0):
    return deriv(lambda x: x * math.exp(k * x), 1.0)
