"""ข้อ 39 — 0.475 on each side is z = 1.96, so k = 196.

``check`` finds k on the normal curve itself."""
from math import erf, sqrt

PARAMS = {'p': 0.95}
ANSWER = 196
VARIANTS = [{'p': 0.9}]
TOL = 1e-3
_T = ((1.63, 0.4485), (1.64, 0.4495), (1.65, 0.4505), (1.66, 0.4515), (1.94, 0.4738), (1.95, 0.4744), (1.96, 0.4750), (1.97, 0.4756))


def solve(p=0.95):
    a = p / 2
    for (z, u), (w, v) in zip(_T, _T[1:]):
        if u <= a <= v:
            return 100 * (z + (w - z) * (a - u) / (v - u))


def check(p=0.95):
    lo, hi = 0.0, 1000.0
    for _ in range(80):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if erf(k / 100 / sqrt(2)) < p else (lo, k)
    return lo
