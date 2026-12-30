"""ข้อ 14 — AD = 12, so DC = √(15² − 12²) = 9.

``check`` searches the whole numbers; ac is the 15."""
from math import sqrt

PARAMS = {'ac': 15}
ANSWER = 9
VARIANTS = [{'ac': 20}]


def solve(ac=15):
    return sqrt(ac * ac - 169 + 25)


def check(ac=15):
    ad = next(h for h in range(1, 13) if h * h + 25 == 169)
    return next(x for x in range(1, ac) if x * x + ad * ad == ac * ac)

