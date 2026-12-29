"""ข้อ 53 — the mean is 12/0.24 = 50 and z = 1.25.

``check`` uses the normal curve itself."""
from math import erf, sqrt

PARAMS = {'mark': 65}
ANSWER = 89.44
TOL = 6e-4
VARIANTS = [{'mark': 64.4}, {'mark': 35}]


def solve(mark=65):
    z = round((mark - 50) / 12, 6)
    area = 100 * {1.2: 0.3849, 1.25: 0.3944}[abs(z)]
    return 50 + area if z > 0 else 50 - area


def check(mark=65):
    mean = 12 / 0.24
    return 50 * (1 + erf((mark - mean) / 12 / sqrt(2)))
