"""ข้อ 14.2 — φ(x) = diag(ax, bx) ((a, b) = (1, 1), the printed xI): φ(x) = 0 only for x = 0, so Ker φ = {0} (unless a = b = 0, when it is R).

The answer is "{0}" or "R". ``check`` solves φ(x) = 0 for x at sample points: a nonzero x with φ(x) = 0 means the kernel is R
(it is a subgroup of R that is either {0} or, being a vector-space kernel, all of R).
"""

import numpy as np

PARAMS = {"a": 1.0, "b": 1.0}
ANSWER = "{0}"
VARIANTS = [{"a": 0.0, "b": 0.0}, {"a": 0.0, "b": 2.0}, {"a": 3.0, "b": -1.0}]


def solve(a=1.0, b=1.0):
    return "R" if a == 0 and b == 0 else "{0}"


def check(a=1.0, b=1.0):
    return "R" if any(np.allclose(np.diag([a * x, b * x]), 0) for x in (0.5, -2.0, 7.0)) else "{0}"
