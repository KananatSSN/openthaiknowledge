"""ข้อ 19 — f(x) = tan(∛(5 − 6x)): f′(x₀) = sec²(u)·(1/3)(5 − 6x₀)^{−2/3}·(−6), u = ∛(5 − 6x₀); f′(1) = −2 sec²(−1).

The answer is the value −2 sec²(1). ``check``: central difference.
"""

import math

PARAMS = {"x0": 1.0}
ANSWER = -2 / math.cos(1.0) ** 2
VARIANTS = [{"x0": 0.0}, {"x0": 0.5}, {"x0": 1.2}]
TOL = 1e-6


def _cbrt(v):
    return math.copysign(abs(v) ** (1 / 3), v)


def solve(x0=1.0):
    w = 5 - 6 * x0
    return -2 * abs(w) ** (-2 / 3) / math.cos(_cbrt(w)) ** 2


def check(x0=1.0):
    def f(x):
        return math.tan(_cbrt(5 - 6 * x))

    h = 1e-6
    return (f(x0 + h) - f(x0 - h)) / (2 * h)
