"""ข้อ 29 — u_xx + u_yy + ln(y/x)u = 0: linear.

The answer is the linear/nonlinear verdict. ``solve`` reads it off the terms (``_pde.classify``);
``check`` tests the residual numerically on random jets (``_pde.classify_numeric``).
"""

from ._pde import classify, classify_numeric

PARAMS = {"eq": "29"}
VARIANTS = [{"eq": "30"}, {"eq": "32"}, {"eq": "25"}]


def solve(eq="29"):
    return classify(eq)[0]


def check(eq="29"):
    return classify_numeric(eq)[0]


ANSWER = solve()
