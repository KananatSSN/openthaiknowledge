"""ข้อ 49 — 0.975 · 120 = 117.

``check`` uses the normal curve itself."""
from math import erf, sqrt

PARAMS = {'n': 120}
ANSWER = 117
VARIANTS = [{'n': 200}]


def solve(n=120):
    return round((1 - 0.025) * n, 9)


def check(n=120):
    return round((1 + erf(1.96 / sqrt(2))) / 2 * n)
