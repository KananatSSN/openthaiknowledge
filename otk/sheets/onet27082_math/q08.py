"""ข้อ 8 — One sheet gives 10 · 6 = 60 tickets, so 17 sheets are needed.

``check`` cuts sheet by sheet; n is the 1000."""
from math import ceil

PARAMS = {'n': 1000}
ANSWER = 17
VARIANTS = [{'n': 1500}]


def solve(n=1000):
    return ceil(n / 60)


def check(n=1000):
    per = max((50 // 5) * (90 // 15), (50 // 15) * (90 // 5))
    assert per * 75 == 50 * 90
    k = 0
    while n > 0:
        n, k = n - per, k + 1
    return k

