"""ข้อ 1 — B has 9 members; with 0 in and 1 out the other 7 are free.

``check`` lists the subsets of B."""
from itertools import combinations

PARAMS = {'top': 20}
ANSWER = 128
VARIANTS = [{'top': 8}, {'top': 25}]


def solve(top=20):
    roots = sum(1 for k in range(1, top + 1) if k * k <= top)
    return 2 ** (2 * roots + 1 - 2)


def check(top=20):
    B = [x for x in range(-top, top + 1) if round(abs(x) ** 0.5) ** 2 == abs(x)]
    return sum(0 in c and 1 not in c for k in range(len(B) + 1) for c in combinations(B, k))
