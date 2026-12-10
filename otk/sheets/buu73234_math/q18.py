"""ข้อ 18 — ∫₋∞⁰ e^{kx}dx (k = 3) = lim_{a→−∞}(1 − e^{ka})/k = 1/k = 1/3.

The answer is 1/k. ``check`` integrates on [−60/k, 0] by Gauss quadrature (the tail is below e^{−60}).
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 3.0}
ANSWER = 1 / 3
VARIANTS = [{"k": 1.0}, {"k": 0.5}, {"k": 10.0}]
TOL = 1e-10


def solve(k=3.0):
    return 1 / k


def check(k=3.0):
    return sum(gauss(lambda x: math.exp(k * x), -(j + 1) * 6 / k, -j * 6 / k) for j in range(10))
