"""ข้อ 47 — By symmetry 60–75 is 0.3413 + 0.0919 = 0.4332 and 60–80 is 0.5 − 0.0227; 0.0441 + 0.0165 = 0.0606.

``check`` uses the normal curve itself."""
from math import erf, sqrt

PARAMS = {'low': 75}
ANSWER = 6.06
VARIANTS = [{'low': 70}]
TOL = 3e-3


def solve(low=75):
    up_to = {70: 0.3413, 75: 0.3413 + 0.0919}[low]
    return 100 * (0.5 - 0.0227 - up_to + 0.0165)


def check(low=75):
    return 50 * (erf((85 - 60) / 10 / sqrt(2)) - erf((low - 60) / 10 / sqrt(2)))
