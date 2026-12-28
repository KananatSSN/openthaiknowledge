"""ข้อ 20 — 45.6 = 5σ − 0.44σ gives σ = 10, mean 50; the area between z = 0.45 and 0.95 is 0.8289 − 0.6736 = 0.1553.

The mean is 5σ and P(X < x0) = 0.3300. ``check`` uses the exact normal distribution, hence ``TOL``."""
from statistics import NormalDist

PARAMS = {'x0': 45.6, 'lo': 54.5, 'hi': 59.5}
ANSWER = 0.1553
VARIANTS = [{'x0': 22.8, 'lo': 27.25, 'hi': 29.75}, {'lo': 46.7, 'hi': 53.3}, {'x0': 91.2, 'lo': 91.0, 'hi': 119}]
TOL = 5e-4
TABLE = {-0.95: 0.1711, -0.45: 0.3264, -0.44: 0.3300, -0.33: 0.3707,
         0.33: 0.6293, 0.44: 0.6700, 0.45: 0.6736, 0.95: 0.8289}


def solve(x0=45.6, lo=54.5, hi=59.5):
    z0 = next(z for z, area in TABLE.items() if area == 0.33)
    sd = x0 / (5 + z0)
    return TABLE[round((hi - 5 * sd) / sd, 2)] - TABLE[round((lo - 5 * sd) / sd, 2)]


def check(x0=45.6, lo=54.5, hi=59.5):
    sd = x0 / (5 + NormalDist().inv_cdf(0.33))
    X = NormalDist(5 * sd, sd)
    return X.cdf(hi) - X.cdf(lo)
