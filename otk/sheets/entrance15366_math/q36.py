"""ข้อ 36 — 88.49% is 0.5 + 0.3849, so z = 1.2: 50 + 12.

``check`` finds z on a normal curve."""
from math import erf, sqrt

PARAMS = {'mean': 50, 's': 10, 'pct': 88.49}
ANSWER = 62
TOL = 1e-4
VARIANTS = [{'s': 5}, {'pct': 11.51}]


def solve(mean=50, s=10, pct=88.49):
    return mean + (1.2 if pct > 50 else -1.2) * s


def check(mean=50, s=10, pct=88.49):
    lo, hi = -4.0, 4.0
    for _ in range(100):
        z = (lo + hi) / 2
        lo, hi = (z, hi) if 50 * (1 + erf(z / sqrt(2))) < pct else (lo, z)
    return mean + lo * s
