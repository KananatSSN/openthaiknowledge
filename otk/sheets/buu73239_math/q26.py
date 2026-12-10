"""ข้อ 26 — x²u_t − u_xx − u = 5: linear.

The answer is the linear/nonlinear verdict. ``solve`` reads it off the terms (``_pde.classify``);
``check`` tests the residual numerically on random jets (``_pde.classify_numeric``).
"""

from ._pde import classify, classify_numeric

PARAMS = {"eq": "26"}
VARIANTS = [{"eq": "27"}, {"eq": "29"}, {"eq": "32"}]


def solve(eq="26"):
    return classify(eq)[0]


def check(eq="26"):
    return classify_numeric(eq)[0]


ANSWER = solve()
