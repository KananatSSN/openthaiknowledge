"""ข้อ 30 — u u_xx + u_xt = cos u: not semilinear (the top-order term u u_xx has a coefficient in u).

The answer is the semilinear verdict. ``solve`` reads it off the terms (``_pde.classify``);
``check`` tests the residual numerically on random jets (``_pde.classify_numeric``).
"""

from ._pde import classify, classify_numeric

PARAMS = {"eq": "30"}
VARIANTS = [{"eq": "31"}, {"eq": "33"}, {"eq": "26"}]


def solve(eq="30"):
    return classify(eq)[1]


def check(eq="30"):
    return classify_numeric(eq)[1]


ANSWER = solve()
