"""ข้อ 48 — ∇f ของ (x + 1)/(x + z) − y² ที่ (−1, 1, 0): ⟨(z − 1)/(x + z)², −2y, −(x + 1)/(x + z)²⟩ = ⟨−1, −2, 0⟩.
``check``: central differences.
"""

from ._f48 import grad, grad_numeric

PARAMS = {"p": (-1.0, 1.0, 0.0)}
ANSWER = (-1.0, -2.0, 0.0)
VARIANTS = [{"p": (1.0, 1.0, 1.0)}, {"p": (0.0, 2.0, 3.0)}, {"p": (2.0, -1.0, -0.5)}]
TOL = 1e-7


def solve(p=(-1.0, 1.0, 0.0)):
    return grad(p)


def check(p=(-1.0, 1.0, 0.0)):
    return grad_numeric(p)
