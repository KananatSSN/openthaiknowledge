"""ข้อ 17 — (dy/dx)³ + 7y = sin x, y(0) = 1: nonlinear, nonhomogeneous, IVP.

The answer is (linear?, homogeneous?, IVP/BVP) (``_ode.nature``); ``check`` measures it from the residual
(``_ode.nature_numeric``). The forcing sin x is written as its value at x = 1 (any nonzero value gives the same answer).
"""

from ._ode import nature, nature_numeric

PARAMS = {"eq": "17"}
ANSWER = (False, False, "IVP")
VARIANTS = [{"eq": "16"}, {"eq": "e1"}, {"eq": "e2"}]


def solve(eq="17"):
    return nature(eq)


def check(eq="17"):
    return nature_numeric(eq)
