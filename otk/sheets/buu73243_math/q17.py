"""ข้อ 15 (digest 17) — y‴ + 3y′ + xy = sin²x, y(0) = y′(0) = y″(0) = y‴(0) = 3: linear, nonhomogeneous, IVP.

The answer is (linear?, homogeneous?, IVP/BVP) (``_ode.nature``); ``check`` measures it from the residual
(``_ode.nature_numeric``). The coefficient x and the forcing sin²x are written as their values at a sample point.
"""

from ._ode import nature, nature_numeric

PARAMS = {"eq": "17"}
ANSWER = (True, False, "IVP")
VARIANTS = [{"eq": "18"}, {"eq": "e1"}, {"eq": "e2"}]


def solve(eq="17"):
    return nature(eq)


def check(eq="17"):
    return nature_numeric(eq)
