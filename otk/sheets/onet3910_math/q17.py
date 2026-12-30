"""ข้อ 17 — 1140/90 = 12.7, so 13 times.

``check`` goes trip by trip; t is the mass in tons."""
from math import ceil

PARAMS = {'t': 1.14}
ANSWER = 13
VARIANTS = [{'t': 1.35}]


def solve(t=1.14):
    return ceil(round(1000 * t) / 90)


def check(t=1.14):
    left, n = round(1000 * t), 0
    while left > 0:
        left, n = left - 90, n + 1
    return n

