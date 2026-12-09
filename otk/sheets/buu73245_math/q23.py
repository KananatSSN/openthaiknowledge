"""ข้อ 13.2 (digest 23) — (a) u u_xxy − u²u_y = 2 ln(t + x): the top-order term u_xxy appears once, to the first power, with the coefficient u:
quasilinear; (b) xu_xx + u_x + u_xt = sin u: the top-order terms are linear with coefficients free of u: semilinear; (c) (u_tt)² + u_xx + u_xt = 0:
fully nonlinear.

The answer is the most specific class for each of (a), (b), (c) (``_pde``), for both parts of the item (which are quasilinear,
which are semilinear).
"""

from ._pde import describe, describe_numeric

PARAMS = {"eqs": ("qa", "qb", "qc")}
ANSWER = ("quasilinear", "semilinear", "fully nonlinear")
VARIANTS = [{"eqs": ("a", "b", "c")}, {"eqs": ("qc", "qa")}, {"eqs": ("b", "qb", "c")}]
NOTE = "Recorded as the most specific class of each equation; a semilinear equation is also quasilinear."


def solve(eqs=("qa", "qb", "qc")):
    return tuple(describe(e)[3] for e in eqs)


def check(eqs=("qa", "qb", "qc")):
    return tuple(describe_numeric(e)[3] for e in eqs)
