"""ข้อ 26 — The other roots are 12 − √11 and 11 − √12: f(1) = (11² − 11)(10² − 12) = 9680, and 9680 − 1 = 9679.

``check`` multiplies out the roots; p is the 12 before √11."""
from math import sqrt

PARAMS = {'p': 12}
ANSWER = 9679
VARIANTS = [{'p': 10}]


def solve(p=12):
    return ((p - 1) ** 2 - 11) * (100 - 12) - 1


def check(p=12):
    poly = [1.0]
    for r in (p + sqrt(11), p - sqrt(11), 11 + sqrt(12), 11 - sqrt(12)):
        poly = [u - r * v for u, v in zip([*poly, 0], [0, *poly])]
    return round(sum(poly[1:]), 6)
