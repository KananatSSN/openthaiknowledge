"""ข้อ 27 — u_xx + u_y = 2cos x: linear.

The answer is the linear/nonlinear verdict. ``solve`` reads it off the terms (``_pde.classify``);
``check`` tests the residual numerically on random jets (``_pde.classify_numeric``).
"""

from ._pde import classify, classify_numeric

PARAMS = {"eq": "27"}
VARIANTS = [{"eq": "28"}, {"eq": "30"}, {"eq": "33"}]


def solve(eq="27"):
    return classify(eq)[0]


def check(eq="27"):
    return classify_numeric(eq)[0]


ANSWER = solve()
