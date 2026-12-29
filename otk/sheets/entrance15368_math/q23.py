"""ข้อ 23 — c = 1 + (2/3) · 8 − 4.

``check`` adds the slopes up in thin strips."""
from math import sqrt

PARAMS = {'end': 4}
ANSWER = 2.3333333333333335
TOL = 1e-6
VARIANTS = [{'end': 9}, {'end': 1}]


def solve(end=4):
    return 1 + 2 / 3 * end ** 1.5 - end


def check(end=4):
    n = 4000
    h = sqrt(end) / n                           # x = t², so the strips are smooth
    return 1 + sum((t - 1) * 2 * t * h for t in ((i + 0.5) * h for i in range(n)))
