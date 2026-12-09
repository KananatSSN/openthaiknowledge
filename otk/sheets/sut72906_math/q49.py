"""ข้อ 49 — อนุพันธ์ในทิศ ⟨6, 2, −9⟩ (|u| = 11) ที่ (−1, 1, 0): (−6 − 4 + 0)/11 = −10/11. ``check``: numeric gradient."""

import math

from ._f48 import grad, grad_numeric

PARAMS = {"p": (-1.0, 1.0, 0.0), "u": (6.0, 2.0, -9.0)}
ANSWER = -10 / 11
VARIANTS = [{"u": (1.0, 0.0, 0.0)}, {"p": (1.0, 1.0, 1.0)}, {"p": (0.0, 2.0, 3.0), "u": (2.0, 3.0, 6.0)}]
TOL = 1e-7


def _dir(g, u):
    return sum(a * b for a, b in zip(g, u)) / math.sqrt(sum(c * c for c in u))


def solve(p=(-1.0, 1.0, 0.0), u=(6.0, 2.0, -9.0)):
    return _dir(grad(p), u)


def check(p=(-1.0, 1.0, 0.0), u=(6.0, 2.0, -9.0)):
    return _dir(grad_numeric(p), u)
