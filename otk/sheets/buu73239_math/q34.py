"""ข้อ 34 — x²u_xx + y²u_yy − (sin u)u = 0: semilinear (coefficients x², y²).

The answer is the semilinear verdict. ``solve`` reads it off the terms (``_pde.classify``);
``check`` tests the residual numerically on random jets (``_pde.classify_numeric``).
"""

from ._pde import classify, classify_numeric

PARAMS = {"eq": "34"}
VARIANTS = [{"eq": "25"}, {"eq": "27"}, {"eq": "30"}]


def solve(eq="34"):
    return classify(eq)[1]


def check(eq="34"):
    return classify_numeric(eq)[1]


ANSWER = solve()
