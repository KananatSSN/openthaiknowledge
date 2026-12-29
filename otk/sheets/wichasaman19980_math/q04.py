"""ข้อ 4 — The 85th percentile is z = 1.04 in the printed table, so the pass mark is 80 + 1.04·3 = 83.12.

``check`` inverts the exact normal distribution; the table rounds z, hence the wider ``TOL``."""
import math
from statistics import NormalDist

PARAMS = {'mean': 80, 'var': 9}
ANSWER = 83.12
VARIANTS = [{'mean': 60, 'var': 4}, {'var': 16}, {'mean': 100, 'var': 25}]
TOL = 2e-4
Z85 = 1.04                                       # printed: area 0.85 to the left


def solve(mean=80, var=9):
    return mean + Z85 * math.sqrt(var)


def check(mean=80, var=9):
    return NormalDist(mean, math.sqrt(var)).inv_cdf(0.85)
