"""ข้อ 8 — One sheet gives 10 · 10 = 100 pieces, so 9 sheets are needed.

``check`` cuts sheet by sheet; n is the 880."""
from math import ceil

PARAMS = {'n': 880}
ANSWER = 9
VARIANTS = [{'n': 1220}]


def solve(n=880):
    return ceil(n / 100)


def check(n=880):
    per = (50 // 5) * (90 // 9)
    assert per * 45 == 50 * 90
    k = 0
    while n > 0:
        n, k = n - per, k + 1
    return k

