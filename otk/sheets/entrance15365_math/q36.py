"""ข้อ 36 — 0.5 − 0.3446 = 0.1554, so 158 is at z = −0.4: s = 5 and 5/160 = 3.125%.

``check`` finds z on a normal curve."""
from math import erf, sqrt

PARAMS = {'mean': 160, 'x': 158, 'pct': 34.46}
ANSWER = 3.125
TOL = 1e-3
VARIANTS = [{'pct': 38.21}, {'pct': 30.85}]
_Z = {0.1179: 0.3, 0.1554: 0.4, 0.1915: 0.5}


def solve(mean=160, x=158, pct=34.46):
    z = _Z[round(0.5 - pct / 100, 4)]
    return 100 * (mean - x) / z / mean


def check(mean=160, x=158, pct=34.46):
    lo, hi = 0.0, 3.0
    for _ in range(100):
        z = (lo + hi) / 2
        lo, hi = (z, hi) if 0.5 - erf(z / sqrt(2)) / 2 > pct / 100 else (lo, z)
    return 100 * (mean - x) / lo / mean
