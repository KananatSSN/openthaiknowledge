"""ข้อ 19 — 178 = 100 + 50 + 20 + 5 + 2 + 1.

``check`` finds the kinds by taking the largest possible value; b is the bill."""
from itertools import combinations

PARAMS = {'b': 322}
ANSWER = 20
VARIANTS = [{'b': 332}]


def solve(b=322):
    kinds = (1, 2, 5, 10, 20, 50, 100)
    fit = [c for c in combinations(kinds, 6) if sum(c) == 500 - b]
    return fit[0][3] if len(fit) == 1 else None


def check(b=322):
    left, used = 500 - b, []
    for v in (100, 50, 20, 10, 5, 2, 1):
        if v <= left:
            used.append(v)
            left -= v
    return used[-4] if left == 0 and len(used) == 6 else None

