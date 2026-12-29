"""ข้อ 4 — ½ log(28 · 325/91) = ½ log 100.

``check`` changes every logarithm to base e."""
from math import log, log10, sqrt

PARAMS = {'n': 28}
ANSWER = 1
VARIANTS = [{'n': 2.8}, {'n': 280}]


def solve(n=28):
    return log10(n * 325 / 91) / 2


def check(n=28):
    return log(sqrt(n)) / log(10) - log(sqrt(325)) / log(1 / 10) + log(91) / log(1 / 100)
