"""ข้อ 33 — u²u_x + u_y = eᵘ: not semilinear (the top-order term u²u_x).

The answer is the semilinear verdict. ``solve`` reads it off the terms (``_pde.classify``);
``check`` tests the residual numerically on random jets (``_pde.classify_numeric``).
"""

from ._pde import classify, classify_numeric

PARAMS = {"eq": "33"}
VARIANTS = [{"eq": "34"}, {"eq": "26"}, {"eq": "29"}]


def solve(eq="33"):
    return classify(eq)[1]


def check(eq="33"):
    return classify_numeric(eq)[1]


ANSWER = solve()
