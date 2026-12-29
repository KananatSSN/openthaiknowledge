"""ข้อ 35 — 3 + 0.0607 + 0.3 · 0.0038 = 3.0618.

``check`` compares the true logarithm."""
from math import log10

PARAMS = {'n': 1153}
ANSWER = 3.0618
VARIANTS = [{'n': 1158}]
TOL = 5e-5


def solve(n=1153):
    return 3 + 0.0607 + (n - 1150) / 10 * (0.0645 - 0.0607)


def check(n=1153):
    return log10(n)
