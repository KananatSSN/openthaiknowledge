"""ข้อ 28 — (cos u)u_tt + u_xx = u: nonlinear (the coefficient cos u).

The answer is the linear/nonlinear verdict. ``solve`` reads it off the terms (``_pde.classify``);
``check`` tests the residual numerically on random jets (``_pde.classify_numeric``).
"""

from ._pde import classify, classify_numeric

PARAMS = {"eq": "28"}
VARIANTS = [{"eq": "29"}, {"eq": "31"}, {"eq": "34"}]


def solve(eq="28"):
    return classify(eq)[0]


def check(eq="28"):
    return classify_numeric(eq)[0]


ANSWER = solve()
