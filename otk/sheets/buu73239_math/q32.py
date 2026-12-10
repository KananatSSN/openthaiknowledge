"""ข้อ 32 — t u_tt − u_xt + u² = 0: semilinear (u_tt and u_xt have coefficients t and −1).

The answer is the semilinear verdict. ``solve`` reads it off the terms (``_pde.classify``);
``check`` tests the residual numerically on random jets (``_pde.classify_numeric``).
"""

from ._pde import classify, classify_numeric

PARAMS = {"eq": "32"}
VARIANTS = [{"eq": "33"}, {"eq": "25"}, {"eq": "28"}]


def solve(eq="32"):
    return classify(eq)[1]


def check(eq="32"):
    return classify_numeric(eq)[1]


ANSWER = solve()
