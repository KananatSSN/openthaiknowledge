"""ข้อ 16 — y″ + 9y = 0, y(0) = 0, y′(−1) = 3: linear, homogeneous, BVP (conditions at two points).

The answer is (linear?, homogeneous?, IVP/BVP) (``_ode.nature``); ``check`` measures it from the residual
(``_ode.nature_numeric``).
"""

from ._ode import nature, nature_numeric

PARAMS = {"eq": "16"}
ANSWER = (True, True, "BVP")
VARIANTS = [{"eq": "17"}, {"eq": "e1"}, {"eq": "e2"}]


def solve(eq="16"):
    return nature(eq)


def check(eq="16"):
    return nature_numeric(eq)
