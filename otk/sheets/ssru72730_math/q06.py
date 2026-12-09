"""ข้อ 1.6 — Σ kⁿxⁿ/n! (k = 2) = e^{kx}.

The answer is the sum at x = 0.5, 1. ``check`` adds 80 terms.
"""

import math

PARAMS = {"k": 2.0}
XS = (0.5, 1.0)
VARIANTS = [{"k": 1.0}, {"k": -3.0}, {"k": 0.5}]
TOL = 1e-12


def solve(k=2.0):
    return tuple(math.exp(k * x) for x in XS)


def check(k=2.0):
    return tuple(sum((k * x) ** n / math.factorial(n) for n in range(80)) for x in XS)


ANSWER = solve()
