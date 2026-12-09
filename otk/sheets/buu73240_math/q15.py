"""ข้อ 15 — (∂z/∂x)² + ∂³z/∂y³ = 2x ∂z/∂x: PDE, order 3, degree 1.

The answer is (ODE/PDE, order, degree) (``_ode.kind``); ``check`` measures it from the residual
(``_ode.kind_numeric``).
"""

from ._ode import kind, kind_numeric

PARAMS = {"eq": "15"}
ANSWER = ("PDE", 3, 1)
VARIANTS = [{"eq": "14"}, {"eq": "17"}, {"eq": "e2"}]


def solve(eq="15"):
    return kind(eq)


def check(eq="15"):
    return kind_numeric(eq)
