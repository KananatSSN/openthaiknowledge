"""ข้อ 22 — t = 2ˣ: t² − 15t − 16 = 0 gives t = 16 and a = 4; the logs join into log₃(10/90).

``check`` finds a by halving."""
from math import log

PARAMS = {'k': 15}
ANSWER = -2
VARIANTS = [{'k': 6}, {'k': 0}]


def solve(k=15):
    a = log((k + (k * k + 64) ** 0.5) / 2) / log(2)
    return log((3 * a - 2) / (5 * a * a + 10)) / log(3)


def check(k=15):
    lo, hi = -10.0, 10.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 2 ** x - k < 16 * 2 ** -x else (lo, x)
    return log(3 * lo - 2) / log(3) + log(5 * lo * lo + 10) / log(1 / 3)
