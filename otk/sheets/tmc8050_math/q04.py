"""ข้อ 4 — 256 → 8 → 3 → log₂ 3 = 1/log₃ 2.

``check`` undoes the three steps by bisection; v is the starting number."""
from math import log, log2

PARAMS = {'v': 256}
ANSWER = log(3) / log(2)
VARIANTS = [{'v': 65536}]


def solve(v=256):
    return log2(log2(log2(v)))


def check(v=256):
    lo, hi = 0.0, 2.2
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 2 ** (2 ** (2 ** x)) < v else (lo, x)
    return lo
