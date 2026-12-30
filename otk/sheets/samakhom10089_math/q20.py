"""ข้อ 20 — z = (50 − 44)/5 = 1.2, so the percentile is 50 + 77/2 = 88.5.

``check`` uses the normal curve itself, rounding the central share to whole per cent as the problem does; x is the mark."""
from math import erf, sqrt

PARAMS = {'x': 50}
ANSWER = 88.5
VARIANTS = [{'x': 38}]


def solve(x=50):
    side = 1 if x > 44 else -1
    assert abs(x - 44) / 5 == 1.2
    return 50 + side * 77 / 2


def check(x=50):
    z = (x - 44) / sqrt(25)
    centre = round(100 * erf(abs(z) / sqrt(2)))
    tail = (100 - centre) / 2
    return 100 - tail if z > 0 else tail
