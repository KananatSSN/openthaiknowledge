"""ข้อ 3 — |a − 2|(a + 4) = 4a: above 2 this is a² − 2a − 8 = 0, a = 4.

Below 2 there is a second solution, √17 − 3 ≈ 1.12; the paper asks for one value, and the whole number is recorded.
``check`` finds every solution by sign changes and keeps the larger one."""
from math import log, sqrt

PARAMS = {'y': 2}
ANSWER = 4
VARIANTS = [{'y': 1}, {'y': 3}]


def solve(y=2):
    k = 2 ** y
    return ((k - 2) + sqrt((k - 2) ** 2 + 32)) / 2


def check(y=2):
    def f(x):
        return log((x - 2) ** 2) / log(4) + log(x + 4) / log(2) + log(x) / log(0.5) - y
    roots, step = [], 0.00731
    x = 0.001
    while x < 40:
        if abs(x - 2) > step and abs(x + step - 2) > 1e-9 and not x < 2 < x + step and f(x) * f(x + step) < 0:
            lo, hi = x, x + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
            roots.append(lo)
        x += step
    return max(roots)
