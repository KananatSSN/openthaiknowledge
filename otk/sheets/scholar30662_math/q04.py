"""ข้อ 4 — If 3ᵇ = 5 − b then log₃(5 − b) = b, so 5 − b solves the first equation: a + b = 5.

``check`` bisects both equations."""
from math import log

PARAMS = {'c': 5}
ANSWER = 5
VARIANTS = [{'c': 7}]


def solve(c=5):
    return c


def check(c=5):
    def root(f, lo, hi):
        for _ in range(100):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if f(x) < 0 else (lo, x)
        return lo
    a = root(lambda x: log(x) / log(3) + x - c, 1e-9, 50.0)
    return a + root(lambda x: 3 ** x + x - c, -50.0, 50.0)
