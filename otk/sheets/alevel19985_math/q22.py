"""ข้อ 22 — 2.5 years is z = 1, so the probability is 1 − 0.8413 = 0.1587.

``check`` uses the exact normal distribution; the table rounds, hence ``TOL``."""
from statistics import NormalDist

PARAMS = {'mean': 2, 'sd': 0.5, 'x': 2.5}
ANSWER = 0.1587
VARIANTS = [{'x': 2.25}, {'x': 1.5}, {'mean': 1, 'sd': 1}]
TOL = 1e-4
TABLE = {-1: 0.1587, -0.5: 0.3085, 0: 0.5, 0.5: 0.6915, 1: 0.8413, 1.5: 0.9332}


def solve(mean=2, sd=0.5, x=2.5):
    return 1 - TABLE[(x - mean) / sd]


def check(mean=2, sd=0.5, x=2.5):
    return NormalDist(-mean, sd).cdf(-x)
