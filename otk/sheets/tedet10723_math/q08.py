"""ข้อ 8 — 6 · 11 − 50 = 16.

``check`` tries the numbers of books; d is the 1 book."""
from statistics import mean

PARAMS = {'d': 1}
ANSWER = 16
VARIANTS = [{'d': 2}]


def solve(d=1):
    return 6 * (10 + d) - 50


def check(d=1):
    b = [6, 9, 10, 11, 14]
    return next(x for x in range(200) if mean(b + [x]) == mean(b) + d)

