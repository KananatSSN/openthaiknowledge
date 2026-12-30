"""ข้อ 17 — (70 − 2w)(50 − 2w) = 1500 gives w = 10.

``check`` tries the widths; s is the 1500."""
from math import sqrt

PARAMS = {'s': 1500}
ANSWER = 10
VARIANTS = [{'s': 2400}]


def solve(s=1500):
    return 30 - sqrt(900 - (3500 - s) / 4)


def check(s=1500):
    return next(w for w in range(25) if (70 - 2 * w) * (50 - 2 * w) == s)

