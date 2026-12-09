"""ข้อ 15 (digest 18) — d²y/dx² = x²y, y(0) = 1, y′(4) = 3: linear, homogeneous, BVP.

The answer is (linear?, homogeneous?, IVP/BVP) (``_ode.nature``); ``check`` measures it from the residual
(``_ode.nature_numeric``). The coefficient x² is written as its value at a sample point.
"""

from ._ode import nature, nature_numeric

PARAMS = {"eq": "18"}
ANSWER = (True, True, "BVP")
VARIANTS = [{"eq": "17"}, {"eq": "e1"}, {"eq": "e2"}]


def solve(eq="18"):
    return nature(eq)


def check(eq="18"):
    return nature_numeric(eq)
