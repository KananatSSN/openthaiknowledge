"""ข้อ 9 — x + (x + 4)(48 − x)/48 = 18 gives x² − 92x + 672 = 0 and x = 8.

``check`` tries the volumes; t is the 18."""
from math import sqrt

PARAMS = {'t': 18}
ANSWER = 8
VARIANTS = [{'t': 24}]


def solve(t=18):
    return 46 - sqrt(46 ** 2 - 48 * t + 192)


def check(t=18):
    return next(x for x in range(48) if 48 * x + (x + 4) * (48 - x) == 48 * t)

