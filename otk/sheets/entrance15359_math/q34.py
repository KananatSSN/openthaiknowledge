"""ข้อ 34 — the part farther than one standard deviation from the mean is 1 − 2(0.3413) = 0.3174 of 20,000.

``check`` finds the same share from the normal curve itself, rounded to four places."""
from math import erf, sqrt

PARAMS = {'z': 1, 'area': 0.3413, 'n': 20000}
ANSWER = 6348
VARIANTS = [{'z': 2, 'area': 0.4772}, {'n': 5000}]


def solve(z=1, area=0.3413, n=20000):
    return round(n * (1 - 2 * area))


def check(z=1, area=0.3413, n=20000):
    one_side = round(erf(z / sqrt(2)) / 2, 4)
    return round(n * (0.5 - one_side) * 2)
