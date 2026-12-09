"""ข้อ 15 (digest 15) — x(d³y/dt³)² = xy⁴: ODE, order 3, degree 2.

The answer is (ODE/PDE, order, degree) (``_ode.kind``); ``check`` measures it from the residual
(``_ode.kind_numeric``). The coefficient x is a nonzero factor of the whole equation and does not change the answer.
"""

from ._ode import kind, kind_numeric

PARAMS = {"eq": "15"}
ANSWER = ("ODE", 3, 2)
VARIANTS = [{"eq": "16"}, {"eq": "e1"}, {"eq": "e2"}]


def solve(eq="15"):
    return kind(eq)


def check(eq="15"):
    return kind_numeric(eq)
