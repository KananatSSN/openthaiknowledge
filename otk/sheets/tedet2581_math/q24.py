"""ข้อ 24 — AM² = MN · MP = 4.

``check`` uses coordinates; p is the 3."""
from math import sqrt

PARAMS = {'p': 3}
ANSWER = 2
TOL = 1e-06
VARIANTS = [{'p': 8}]


def solve(p=3):
    return sqrt(1 + p)


def check(p=3):
    # A = (0, 1), B = (0, 0), C = (1, 0); P = (c, 0) with c found by bisection from MN : NP
    def parts(c):
        m, n = c / (c + 1), 1.0                  # x of M on y = x and x of N
        return m, n - m, c - n
    lo, hi = 1.0 + 1e-9, 100.0
    for _ in range(200):
        c = (lo + hi) / 2
        m, u, v = parts(c)
        lo, hi = (lo, c) if v / u > p else (c, hi)
    return round(m / u, 6)

