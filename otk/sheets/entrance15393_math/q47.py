"""ข้อ 47 — 45 + 1.96·2 = 48.92, z = (48.92 − 57)/4 = −2.02 and 0.5 − 0.4783 = 0.0217.

``check`` uses the normal curve itself."""
from math import erf, sqrt

PARAMS = {'men': 57}
ANSWER = 2.17
VARIANTS = [{'men': 57.08}]
TOL = 3e-3
_A = {1.96: 0.4750, 1.98: 0.4762, 2.00: 0.4773, 2.02: 0.4783, 2.04: 0.4793}


def solve(men=57):
    z = round((men - (45 + 1.96 * 2)) / 4, 2)
    return 100 * (0.5 - _A[z])


def check(men=57):
    def below(z):
        return (1 + erf(z / sqrt(2))) / 2
    lo, hi = 0.0, 5.0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if below(m) < 0.975 else (lo, m)
    return 100 * below((45 + 2 * lo - men) / 4)
