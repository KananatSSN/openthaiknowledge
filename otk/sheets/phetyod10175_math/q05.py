"""ข้อ 5 — For a ≥ 2 the largest value is at (4, 3): 4a² + 3a − 4 = 72, so a = 4.

``check`` maximises over all the corners and bisects a."""
from math import sqrt

PARAMS = {'top': 72}
ANSWER = 4
VARIANTS = [{'top': 41}]


def solve(top=72):
    return (-3 + sqrt(9 + 16 * (top + 4))) / 8


def check(top=72):
    def best(a):
        return max((a * a - 1) * x + a * y for x, y in ((2, 1), (4, 1), (4, 3), (2, 5)))
    lo, hi = 2.0, 50.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if best(a) < top else (lo, a)
    return lo
