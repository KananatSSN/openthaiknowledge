"""ข้อ 14 — x² + y² = 16 and xy = 9/2, so (x² − y²)² = 256 − 81 = 175.

``check`` finds x by halving and takes y from the second equation."""
from math import log, sqrt

PARAMS = {'s': 16}
ANSWER = 13.228756555322953
VARIANTS = [{'s': 15}, {'s': 41}]


def solve(s=16):
    return sqrt(s * s - 81)


def check(s=16):
    def l3(v):
        return log(v) / log(3)

    def y_of(x):                                # log₃ x + log₃ y = 2 − log₃ 2
        return 3 ** (2 - l3(2) - l3(x))

    def f(x):
        return 9 ** l3(x) + 4 ** (log(y_of(x)) / log(2)) - s
    lo, hi = 4.5 ** 0.5, 50.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    return abs(lo ** 2 - y_of(lo) ** 2)
