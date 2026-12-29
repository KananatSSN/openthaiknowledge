"""ข้อ 43 — 18^(4x − 1)·25^(6x − 1 − 2x) = 450^(4x − 1) = 1 gives x = 1/4.

``check`` bisects on the logarithms."""
from math import log

PARAMS = {'k': 2}                               # the right side is 25^(kx)
ANSWER = 2500
VARIANTS = [{'k': 1}]


def solve(k=2):
    return 10000 * log(450) / (4 * log(18) + (6 - k) * log(25))


def check(k=2):
    def g(x):
        return (4 * x - 1) * log(2) + (4 * x - 1) * log(9) + (6 * x - 1) * log(25) - k * x * log(25)
    lo, hi = -10.0, 10.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if g(x) < 0 else (lo, x)
    return 10000 * lo
