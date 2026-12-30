"""ข้อ 8 — f(2) = 0 gives 1 + log_{1/5} a = 0, so a = 5.

``check`` finds a by bisection; x0 is the point where the graph meets the X axis."""
from math import log

PARAMS = {'x0': 2}
ANSWER = 5
VARIANTS = [{'x0': 4}]


def solve(x0=2):
    return 5 ** log(x0, 2)


def check(x0=2):
    lo, hi = 1e-6, 1e6
    for _ in range(300):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if log(x0) / log(2) + log(a) / log(1 / 5) > 0 else (lo, a)
    return round(lo, 6)
