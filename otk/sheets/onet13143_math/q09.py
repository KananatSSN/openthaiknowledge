"""ข้อ 9 — 96 − 30 = 66 = 22/7 · (16 + 5r²), so r = 1.

``check`` closes in on the radius by halving; w is the 30."""
from math import sqrt

PARAMS = {'w': 30}
ANSWER = 1
TOL = 1e-09
VARIANTS = [{'w': 41}]


def solve(w=30):
    return sqrt(((96 - w) * 7 / 22 - 16) / 5)


def check(w=30):
    low, high = 0, 4
    for _ in range(80):
        r = (low + high) / 2
        low, high = (r, high) if 8 * 12 - 22 / 7 * 4 * 4 - 5 * 22 / 7 * r * r > w else (low, r)
    return low

