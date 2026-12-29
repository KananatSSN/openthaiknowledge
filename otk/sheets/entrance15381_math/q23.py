"""ข้อ 23 — 2x + 2 = 7 − 2x gives x = 5/4, and log₄(1/4) + log₄ 2 = −1/2.

``check`` halves for x in the printed equation."""
from math import log

PARAMS = {'k': 729}
ANSWER = -0.5
VARIANTS = [{'k': 3 ** 7}, {'k': 3 ** 9}]


def solve(k=729):
    n = round(log(k) / log(3))
    x = (n - 1) / 4
    return log((x - 1) * (4 * x - 3)) / log(4)


def check(k=729):
    lo, hi = -10.0, 10.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 9 ** (x + 1) < k * 3 ** (1 - 2 * x) else (lo, x)
    return round(log(lo - 1) / log(4) + log(4 * lo - 3) / log(4), 9)
