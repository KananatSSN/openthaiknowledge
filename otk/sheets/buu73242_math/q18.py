"""ข้อ 13.2 (digest 18) — (a) t u_xxy − x²u_y = t⁵u is linear, hence semilinear; (b) xu_xx + u_x + u u_xt = sin t: the top-order
term u u_xt has the coefficient u, so quasilinear; (c) u_tt + u u_xx + u_xt = 0: quasilinear.

The answer is the most specific of semilinear / quasilinear / fully nonlinear for each (``_pde``).
"""

from ._pde import describe, describe_numeric

PARAMS = {"eqs": ("18a", "18b", "18c")}
ANSWER = ("semilinear", "quasilinear", "quasilinear")
VARIANTS = [{"eqs": ("17a", "17b", "17c")}, {"eqs": ("17a", "18a")}, {"eqs": ("18c", "17c", "17b")}]


def solve(eqs=("18a", "18b", "18c")):
    return tuple(describe(e)[2] for e in eqs)


def check(eqs=("18a", "18b", "18c")):
    return tuple(describe_numeric(e)[2] for e in eqs)
