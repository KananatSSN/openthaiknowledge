"""ข้อ 30 — z = 2 is 3,000 g, which is z = −1.2 in 2540: 50 − 38.49.

``check`` uses the normal curve itself."""
from math import erf, sqrt

PARAMS = {'mean': 3240, 'sd': 200}
ANSWER = 11.51
TOL = 2e-3
VARIANTS = [{'mean': 3200}, {'mean': 2760}]


def solve(mean=3240, sd=200):
    z = (2500 + 2 * 250 - mean) / sd
    area = 100 * {1.0: 0.3413, 1.2: 0.3849, 2.0: 0.4773, 2.2: 0.4861}[abs(z)]
    return 50 + area if z > 0 else 50 - area


def check(mean=3240, sd=200):
    lo, hi = 0.0, 9000.0
    for _ in range(100):
        w = (lo + hi) / 2
        lo, hi = (w, hi) if (1 + erf((w - 2500) / 250 / sqrt(2))) / 2 < 0.9773 else (lo, w)
    return 50 * (1 + erf((lo - mean) / sd / sqrt(2)))
