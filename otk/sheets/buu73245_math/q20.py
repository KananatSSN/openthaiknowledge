"""ข้อ 13.1 (digest 20) — u_xx + u_x − 5u_t = u: order 2, linear, homogeneous.

The answer is (order, linear?, homogeneous?) (``_pde.describe``); ``check`` tests the residual numerically.
"""

from ._pde import describe, describe_numeric

PARAMS = {"eq": "b"}
ANSWER = (2, True, True)
VARIANTS = [{"eq": "a"}, {"eq": "qa"}, {"eq": "qb"}]


def solve(eq="b"):
    return describe(eq)[:3]


def check(eq="b"):
    return describe_numeric(eq)[:3]
