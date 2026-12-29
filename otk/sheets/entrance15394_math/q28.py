"""ข้อ 28 — bₙ = (1/2 + 1/4 + … + 1/2ⁿ) ln 2 → ln 2.

``check`` takes the roots one after another."""
from math import log, sqrt

PARAMS = {'c': 2}
ANSWER = log(2)
VARIANTS = [{'c': 3}]


def solve(c=2):
    return log(c)


def check(c=2):
    x, b = c, 0
    for _ in range(60):
        x = sqrt(x)
        b += log(x)
    return b
