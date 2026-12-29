"""ข้อ 30 — 11.77 is z = 0.66 with area 0.7454; taking off 0.09 leaves 0.6554, z = 0.40, so a = 10.45 + 0.8 = 11.25.

``check`` uses the exact normal distribution, hence ``TOL``."""
from statistics import NormalDist

PARAMS = {'mean': 10.45, 'sd': 2, 'hi': 11.77}
ANSWER = 11.25
VARIANTS = [{'mean': 20.45, 'hi': 21.77}, {'sd': 5, 'hi': 13.75}, {'mean': 50, 'sd': 10, 'hi': 56.6}]
TOL = 1e-4
TABLE = {0.40: 0.6554, 0.57: 0.7157, 0.66: 0.7454, 0.87: 0.8078, 1.70: 0.9554}


def solve(mean=10.45, sd=2, hi=11.77):
    area = round(TABLE[round((hi - mean) / sd, 2)] - 0.09, 4)
    return mean + sd * next(z for z, a in TABLE.items() if a == area)


def check(mean=10.45, sd=2, hi=11.77):
    X = NormalDist(mean, sd)
    return X.inv_cdf(X.cdf(hi) - 0.09)
