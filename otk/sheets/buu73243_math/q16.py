"""ข้อ 15 (digest 16) — (∂u/∂t)⁴ = ∂³u/∂x³: PDE, order 3, degree 1 (the power of the highest-order derivative).

The answer is (ODE/PDE, order, degree) (``_ode.kind``); ``check`` measures it from the residual
(``_ode.kind_numeric``).
"""

from ._ode import kind, kind_numeric

PARAMS = {"eq": "16"}
ANSWER = ("PDE", 3, 1)
VARIANTS = [{"eq": "15"}, {"eq": "17"}, {"eq": "e2"}]


def solve(eq="16"):
    return kind(eq)


def check(eq="16"):
    return kind_numeric(eq)
