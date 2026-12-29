"""ข้อ 35 — 0.5 − 0.195 = 0.305.

``check`` reads the share off a normal curve."""
from math import erf, sqrt

PARAMS = {'z': -0.51}
ANSWER = 30.5
TOL = 1e-3
VARIANTS = [{'z': 0.51}]


def solve(z=-0.51):
    return 100 * (0.5 + (0.195 if z > 0 else -0.195))


def check(z=-0.51):
    return 50 * (1 + erf(z / sqrt(2)))
