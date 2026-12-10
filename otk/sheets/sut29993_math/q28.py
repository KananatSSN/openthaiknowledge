"""ข้อ 28–35 — f(x) = (x² + p)/(x² − q²) (p = 1, q = 2). ข้อ 28: เส้นกำกับแนวนอน y = 1 (ratio of leading coefficients).

The answer is (1,). ``check`` evaluates f far out on both sides.
"""

from ._curve import f

PARAMS = {"p": 1.0, "q": 2.0}
ANSWER = (1.0,)
VARIANTS = [{"p": 3.0}, {"q": 1.0}, {"p": -2.0, "q": 3.0}]
TOL = 1e-6


def solve(p=1.0, q=2.0):
    return (1.0,)


def check(p=1.0, q=2.0):
    ends = {round(f(p, q, x), 6) for x in (1e7, -1e7)}
    return tuple(sorted(ends))
