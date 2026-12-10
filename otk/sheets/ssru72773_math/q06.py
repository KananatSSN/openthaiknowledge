"""ข้อ 6 — 1/((k + c)√k + k√(k + c)) = (1/c)(1/√k − 1/√(k + c)) (c = 1; divide by √k√(k + c)(√(k + c) + √k)): telescoping to
(1/c)Σⱼ₌₁ᶜ 1/√j = 1 for c = 1. Converges.

The answer is the sum. ``check`` adds the terms to N = 2.5·10⁵ and 10⁶ and removes the 1/√N tail by Richardson extrapolation.
"""

import math

PARAMS = {"c": 1}
ANSWER = 1.0
VARIANTS = [{"c": 2}, {"c": 3}, {"c": 5}]
TOL = 1e-5


def solve(c=1):
    return sum(1 / math.sqrt(j) for j in range(1, c + 1)) / c


def check(c=1):
    s, part = 0.0, {}
    for k in range(1, 10 ** 6 + 1):
        s += 1 / ((k + c) * math.sqrt(k) + k * math.sqrt(k + c))
        if k in (250000, 10 ** 6):
            part[k] = s
    return 2 * part[10 ** 6] - part[250000]
