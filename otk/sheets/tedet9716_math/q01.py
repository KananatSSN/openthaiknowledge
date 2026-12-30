"""ข้อ 1 — Push the lawns together: (60 − 2w)(20 − w) = 750.

``check`` tries the widths and takes the paths away; s is the 750."""
from math import sqrt

PARAMS = {'s': 750}
ANSWER = 5
VARIANTS = [{'s': 1008}]


def solve(s=750):
    return 25 - sqrt(625 - (1200 - s) / 2)


def check(s=750):
    return next(w for w in range(1, 20) if 1200 - (60 * w + 2 * 20 * w - 2 * w * w) == s)

