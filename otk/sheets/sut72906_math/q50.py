"""ข้อ 50 — ระนาบสัมผัสที่ (−1, 1, 0): normal ∇f = ⟨−1, −2, 0⟩, so −(x + 1) − 2(y − 1) = 0, i.e. x + 2y = 1 (option 2).

f(−1, 1, 0) = −1, so the point is not on f = 0 as printed; the key's plane is the one through the point normal to ∇f
(tangent to the level surface f = −1). The answer is the plane scaled to x-coefficient 1: ((1, 2, 0), 1).
``check`` uses the numeric gradient.
"""

from ._f48 import grad, grad_numeric

PARAMS = {"p": (-1.0, 1.0, 0.0)}
ANSWER = ((1.0, 2.0, 0.0), 1.0)
VARIANTS = [{"p": (1.0, 1.0, 1.0)}, {"p": (0.0, 2.0, 3.0)}, {"p": (2.0, -1.0, -0.5)}]
TOL = 1e-7
NOTE = ("f(−1, 1, 0) = −1, so the point is not on f = 0 as printed; x + 2y = 1 is the plane through it normal to ∇f "
        "(tangent to the level surface f = −1).")


def _plane(g, p):
    lead = next(c for c in g if abs(c) > 1e-12)
    n = tuple(c / lead + 0.0 for c in g)
    return (n, sum(a * b for a, b in zip(n, p)))


def solve(p=(-1.0, 1.0, 0.0)):
    return _plane(grad(p), p)


def check(p=(-1.0, 1.0, 0.0)):
    return _plane(grad_numeric(p), p)
