"""ข้อ 37 — 1 − e^(1 − x) = 1/2 gives x = 1 + ln 2.

``check`` bisects on the curve."""
from math import exp, log

PARAMS = {'p': 0.5}
ANSWER = 1 + log(2)
VARIANTS = [{'p': 0.25}]


def solve(p=0.5):
    return 1 - log(1 - p)


def check(p=0.5):
    lo, hi = 1.0, 50.0
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 1 - exp(1 - m) < p else (lo, m)
    return lo
