"""ข้อ 13.1 (digest 19) — (u_xxy)² + u_yy = e^{xy}: order 3, nonlinear, nonhomogeneous.

The answer is (order, linear?, homogeneous?) (``_pde.describe``); ``check`` tests the residual numerically.
"""

from ._pde import describe, describe_numeric

PARAMS = {"eq": "a"}
ANSWER = (3, False, False)
VARIANTS = [{"eq": "b"}, {"eq": "qa"}, {"eq": "qb"}]


def solve(eq="a"):
    return describe(eq)[:3]


def check(eq="a"):
    return describe_numeric(eq)[:3]
