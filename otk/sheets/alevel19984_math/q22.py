"""ข้อ 22 — σ = 1.2 and z = (500 − 498.2)/1.2 = 1.5, so the probability is 1 − 0.9332 = 0.0668.

``check`` uses the exact normal distribution; the table rounds, hence ``TOL``."""
import math
from statistics import NormalDist

PARAMS = {'mean': 498.2, 'var': 1.44, 'x': 500}
ANSWER = 0.0668
VARIANTS = [{'x': 499.4}, {'mean': 499.4}, {'var': 51.84}]
TOL = 1e-4
TABLE = {0.25: 0.5987, 0.50: 0.6915, 1.00: 0.8413, 1.50: 0.9332}


def solve(mean=498.2, var=1.44, x=500):
    return 1 - TABLE[round((x - mean) / math.sqrt(var), 2)]


def check(mean=498.2, var=1.44, x=500):
    return NormalDist(-mean, math.sqrt(var)).cdf(-x)
