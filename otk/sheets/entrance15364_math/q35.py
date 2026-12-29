"""ข้อ 35 — 15.7 is at z = 0.14, so 3.14s = 15.7, s = 5 and the mean is 15; 13 and 18 are at −0.4 and 0.6.

``check`` measures the area under a normal curve."""
from math import erf, sqrt

PARAMS = {'x': 15.7, 'low': 13, 'high': 18}
ANSWER = 38.12
TOL = 5e-4
VARIANTS = [{'high': 16}, {'low': 14, 'high': 17}]
_AREA = {0.13: 0.0517, 0.14: 0.0557, 0.2: 0.0793, 0.4: 0.1554, 0.6: 0.2258, 0.7: 0.2580}


def solve(x=15.7, low=13, high=18):
    s = x / (3 + 0.14)
    return 100 * (_AREA[round((high - 3 * s) / s, 2)] + _AREA[round((3 * s - low) / s, 2)])


def check(x=15.7, low=13, high=18):
    def below(z):
        return (1 + erf(z / sqrt(2))) / 2
    lo, hi = 0.0, 1.0
    for _ in range(100):
        z = (lo + hi) / 2
        lo, hi = (z, hi) if below(z) < 0.5557 else (lo, z)
    s = x / (3 + lo)
    return 100 * (below(high / s - 3) - below(low / s - 3))
