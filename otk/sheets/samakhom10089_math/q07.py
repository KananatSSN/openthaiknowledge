"""ข้อ 7 — (4y + 4) log 2 − y log 3 = 3 log 2 + log 3 gives y = (log 3 − log 2)/(4 log 2 − log 3), x = 6 log 2/(4 log 2 − log 3).

``check`` bisects for x; the answer is the value of x, and N replaces 24."""
from math import log

PARAMS = {'N': 24}
ANSWER = 6 * log(2) / (4 * log(2) - log(3))
VARIANTS = [{'N': 6}]


def solve(N=24):
    y = (log(N) - 4 * log(2)) / (4 * log(2) - log(3))
    return 2 + 2 * y


def check(N=24):
    lo, hi = -50.0, 50.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 2 ** (2 * x) * 3 ** (-(x - 2) / 2) < N else (lo, x)
    return lo
