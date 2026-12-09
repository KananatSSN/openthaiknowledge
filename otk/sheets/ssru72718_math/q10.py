"""ข้อ 10 — f = xe^{−kx} (k = 1): f″ = k(kx − 2)e^{−kx}, changing sign at x = 2/k: the inflection point is (2, 2/e²).

The answer is the point. ``check`` finds the sign change of the numeric f″ by bisection.
"""

import math

from otk.sheets.buu73217_math._num import deriv2

PARAMS = {"k": 1.0}
ANSWER = (2.0, 2 / math.e ** 2)
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": 3.0}]
TOL = 1e-6


def solve(k=1.0):
    x = 2 / k
    return (x, x * math.exp(-k * x))


def check(k=1.0):
    def f(x):
        return x * math.exp(-k * x)

    lo, hi = 1e-6, 50.0 / k
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if deriv2(f, mid, 1e-3) < 0 else (lo, mid)
    x = (lo + hi) / 2
    return (x, f(x))
