"""ข้อ 36 — 729 = 9³, so log₂ x = 3.

``check`` tests numbers."""
from math import log2

PARAMS = {'v': 729}
ANSWER = 8
VARIANTS = [{'v': 81}]


def solve(v=729):
    k = 0
    while 9 ** k < v:
        k += 1
    return 2 ** k


def check(v=729):
    r = [x for x in range(1, 200) if abs(9 ** log2(x) - v) < 1e-6]
    return r[0] if len(r) == 1 else None
