"""ข้อ 13.1 (digest 21) — u_tt − 2u_xx + u_xt = cos u: order 2, nonlinear.

The answer is (order, linear?) (``_pde.describe``); ``check`` tests the residual numerically.
"""

from ._pde import describe, describe_numeric

PARAMS = {"eq": "c"}
ANSWER = (2, False)
VARIANTS = [{"eq": "a"}, {"eq": "b"}, {"eq": "qa"}]
NOTE = "Recorded as (order, linear?): whether the nonlinear term cos u makes the equation nonhomogeneous depends on the convention."


def solve(eq="c"):
    return describe(eq)[:2]


def check(eq="c"):
    return describe_numeric(eq)[:2]
