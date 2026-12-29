"""ข้อ 3 — the right side is log₃ of x(√(x + 5) − √(x − 5))² = 2x(x − √(x² − 25)), so √(x² − 25) = 12.

``check`` halves the equation as printed."""
from math import log, sqrt

PARAMS = {'c': 12, 'd': 5}
ANSWER = 13
VARIANTS = [{'c': 4, 'd': 3}, {'c': 15, 'd': 8}]


def solve(c=12, d=5):
    return sqrt(c * c + d * d)


def check(c=12, d=5):
    def f(x):
        return log(2 * x) / log(3) + log(x - c) / log(3) - log(sqrt(x) * (sqrt(x + d) - sqrt(x - d))) / log(sqrt(3))
    lo, hi = c + 1e-9, 1000.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if f(x) < 0 else (lo, x)
    return round(lo, 9)
