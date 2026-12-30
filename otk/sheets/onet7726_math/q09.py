"""ข้อ 9 — 50/(3.14 · 4) = 3.98, so 4 metres.

``check`` raises the tank metre by metre; v is the 50."""
from math import ceil

PARAMS = {'v': 50}
ANSWER = 4
VARIANTS = [{'v': 70}]


def solve(v=50):
    return ceil(v / (3.14 * 4))


def check(v=50):
    h = 1
    while 3.14 * 2 * 2 * h < v:
        h += 1
    return h

