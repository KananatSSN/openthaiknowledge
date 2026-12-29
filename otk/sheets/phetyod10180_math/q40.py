"""ข้อ 40 — xy = (x − 2y)² gives x = 4y (x = y makes x − 2y negative), and log_√2 4 = 4.

``check`` bisects for the ratio beyond 2; c is the multiple of y."""
from math import log, sqrt

PARAMS = {'c': 2}
ANSWER = 4
VARIANTS = [{'c': 6}]


def solve(c=2):
    t = (2 * c + 1 + sqrt(4 * c + 1)) / 2
    return 2 * log(t) / log(2)


def check(c=2):
    lo, hi = c + 1e-9, 1000.0
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if log(t) > 2 * log(t - c) else (lo, t)
    return log(lo) / log(sqrt(2))
