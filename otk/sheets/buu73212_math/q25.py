"""ข้อ 25 — lim_{x→0⁺}(e^{kx}/x − 1/x) (k = 2) = lim (e^{kx} − 1)/x = k = 2.

The answer is k. ``check`` evaluates just right of 0 with a Richardson step.
"""

import math

PARAMS = {"k": 2.0}
ANSWER = 2.0
VARIANTS = [{"k": 1.0}, {"k": -3.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=2.0):
    return k


def check(k=2.0):
    def f(x):
        return math.expm1(k * x) / x

    return 2 * f(5e-6) - f(1e-5)
