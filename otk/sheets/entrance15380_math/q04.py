"""ข้อ 4 — the left side is ln (x − 2)², so −4x + 4 = 1.

``check`` finds the change of sign of the printed equation."""
from math import log

PARAMS = {'c': 2}
ANSWER = 0.75
VARIANTS = [{'c': 4}, {'c': 5}]


def solve(c=2):
    return (c * c - 1) / (2 * c)


def check(c=2):
    def f(x):
        return 2 * log(10) * log(abs(x - c)) / log(10) - log(x * x + 1)
    lo, hi = -10.0, c - 1e-9
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if f(x) > 0 else (lo, x)
    return round(lo, 9)
