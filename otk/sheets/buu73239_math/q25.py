"""ข้อ 25 — x y u_xy − u u_x = 0: nonlinear (the product u u_x).

The answer is the linear/nonlinear verdict. ``solve`` reads it off the terms (``_pde.classify``);
``check`` tests the residual numerically on random jets (``_pde.classify_numeric``).
"""

from ._pde import classify, classify_numeric

PARAMS = {"eq": "25"}
VARIANTS = [{"eq": "26"}, {"eq": "28"}, {"eq": "31"}]


def solve(eq="25"):
    return classify(eq)[0]


def check(eq="25"):
    return classify_numeric(eq)[0]


ANSWER = solve()
