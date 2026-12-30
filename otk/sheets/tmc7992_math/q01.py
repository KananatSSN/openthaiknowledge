"""ข้อ 1 — The exponent is 1/2 + 1/4 + 1/8 = 7/8.

``check`` evaluates the nested root; n is the number of roots."""
from math import log, sqrt

PARAMS = {'n': 3}
ANSWER = 7 / 8
VARIANTS = [{'n': 4}]


def solve(n=3):
    return 1 - 1 / 2 ** n


def check(n=3):
    v = 1
    for _ in range(n):
        v = sqrt(3 * v)
    return log(v) / log(3)
