"""ข้อ 31 — u_xxy − (ln u)u_yy = 4: semilinear (the top-order term u_xxy is linear with coefficient 1).

The answer is the semilinear verdict. ``solve`` reads it off the terms (``_pde.classify``);
``check`` tests the residual numerically on random jets (``_pde.classify_numeric``).
"""

from ._pde import classify, classify_numeric

PARAMS = {"eq": "31"}
VARIANTS = [{"eq": "32"}, {"eq": "34"}, {"eq": "27"}]


def solve(eq="31"):
    return classify(eq)[1]


def check(eq="31"):
    return classify_numeric(eq)[1]


ANSWER = solve()
