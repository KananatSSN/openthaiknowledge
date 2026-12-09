"""ข้อ 16 — ตัวประกอบปริพันธ์: (M_y − N_x)/N = (2x² − 4xy + k − 1)/(x − 2y) = 2x when k = 1, so μ = e^{x²}.

The answer is a in μ = e^{a x²}: 1. ``check`` tries a = −2, −1.5, …, 2 with a finite-difference exactness test (``_eq15``).
"""

import math

from ._eq15 import exact, mn

PARAMS = {"k": 1.0}
ANSWER = 1.0
VARIANTS = [{"k": 1.0, "s": 2.0}, {"k": 1.0, "s": -1.0}, {"k": 1.0, "s": 0.5}]


def solve(k=1.0, s=1.0):
    """s scales the whole equation, which leaves μ unchanged."""
    return 1.0 if k == 1.0 else None


def check(k=1.0, s=1.0):
    m, n = mn(k)
    for a in [j / 2 for j in range(-4, 5)]:
        if exact(lambda x, y: s * m(x, y), lambda x, y: s * n(x, y), lambda x, y, a=a: math.exp(a * x * x)):
            return a
    return None
