"""ข้อ 13.1 (digest 17) — (a) (u_xxyx)⁵ + u_yy = eˣ: order 4, nonlinear; (b) u_xx + u_x − 5u_t = u²: order 2, nonlinear;
(c) u_xtt − 2u_xx + u_xt = cos u: order 3, nonlinear.

The answer is (order, linear?) for each (``_pde.describe``; ``check`` tests the residuals numerically). Homogeneity is not
recorded: (a) is nonhomogeneous (eˣ), but for the nonlinear (b) and (c) it depends on the textbook's convention.
"""

from ._pde import describe, describe_numeric

PARAMS = {"eqs": ("17a", "17b", "17c")}
ANSWER = ((4, False), (2, False), (3, False))
VARIANTS = [{"eqs": ("18a", "18b", "18c")}, {"eqs": ("17a", "18a")}, {"eqs": ("18c", "17c", "17b")}]
NOTE = ("Recorded as (order, linear?) per equation; the transcriber left the item blank because homogeneity of the nonlinear "
        "equations (b) and (c) is convention-dependent.")


def solve(eqs=("17a", "17b", "17c")):
    return tuple(describe(e)[:2] for e in eqs)


def check(eqs=("17a", "17b", "17c")):
    return tuple(describe_numeric(e)[:2] for e in eqs)
