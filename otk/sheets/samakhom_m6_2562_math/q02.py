"""ข้อ 2 — the right side is log 2ˣ, so 2ˣ + x − 17 = 2ˣ and x = 17.

``c`` is the 17. ``check`` uses bisection on the printed equation."""
import math

PARAMS = {'c': 17}
ANSWER = 17
TOL = 1e-5
VARIANTS = [{'c': 5}, {'c': 9}, {'c': 3}]


def solve(c):
    return c


def check(c):
    def g(x):
        v = 2 ** x + x - c
        return -1 if v <= 0 else math.log10(v) - x + x * math.log10(5)
    lo, hi = 0.0, 25.0
    for _ in range(60):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if g(x) < 0 else (lo, x)
    return lo
