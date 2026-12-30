"""ข้อ 13 — With L = log₂ x: −L² > −2, so |L| < √2 and the sum of the squares of the ends is 4.

``check`` finds the ends by bisection on the inequality; c is the factor 0.25."""
from math import log2

PARAMS = {'c': 0.25}
ANSWER = 4
VARIANTS = [{'c': 1 / 16}]


def solve(c=0.25):
    return -2 * log2(c)


def check(c=0.25):
    def holds(L):
        x = 2 ** L
        return x ** (1 - log2(x)) > c * x
    total = 0
    for far in (-9.0, 9.0):
        lo, hi = 0.0, far                  # holds at 0, fails far away
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if holds(m) else (lo, m)
        total += lo * lo
    return round(total, 9)
