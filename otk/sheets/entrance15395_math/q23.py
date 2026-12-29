"""ข้อ 23 — The logs join to log₂ 3 · log₃ n = log₂ n, and the right side is ln 6: n = 2⁶.

``check`` subtracts the terms until the two sides agree."""
from math import log, log10, sqrt

PARAMS = {'c': 36}
ANSWER = 64
VARIANTS = [{'c': 16}]


def solve(c=36):
    return 2 ** sqrt(c)


def check(c=36):
    goal = 10 ** -log10(2) * log(c)
    s, n = log(log(3) / log(2)), 3
    while s < goal - 1e-9 and n < 10 ** 5:
        n += 1
        s -= log(log(n - 1) / log(n))
    return n if abs(s - goal) < 1e-9 else None
