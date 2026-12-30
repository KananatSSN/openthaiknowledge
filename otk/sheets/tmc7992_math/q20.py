"""ข้อ 20 — 10^(−0.01t) = 0.1 gives t = 100.

``check`` bisects the time; n is the number of patients."""
from math import log10

PARAMS = {'n': 1800}
ANSWER = 100
VARIANTS = [{'n': 1980}]


def solve(n=1800):
    return -100 * log10(1 - n / 2000)


def check(n=1800):
    lo, hi = 0.0, 1000.0
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if 2000 * (1 - 10 ** (-0.01 * t)) < n else (lo, t)
    return round(lo, 7)
