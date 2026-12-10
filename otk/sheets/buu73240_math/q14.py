"""ข้อ 14 — (d²y/dx²) + (dy/dx)⁴ = x(d³y/dx³)²: ODE, order 3, degree 2.

The answer is (ODE/PDE, order, degree) (``_ode.kind``); ``check`` measures it from the residual
(``_ode.kind_numeric``).
"""

from ._ode import kind, kind_numeric

PARAMS = {"eq": "14"}
ANSWER = ("ODE", 3, 2)
VARIANTS = [{"eq": "15"}, {"eq": "e1"}, {"eq": "e2"}]


def solve(eq="14"):
    return kind(eq)


def check(eq="14"):
    return kind_numeric(eq)
