"""ข้อ 57 — 3 ways to choose the domain and 2² functions on it.

``check`` lists the subsets of A × B."""
from itertools import combinations, product

PARAMS = {'n': 3}
ANSWER = 12
VARIANTS = [{'n': 4}, {'n': 2}]


def solve(n=3):
    return n * (n - 1) // 2 * 4


def check(n=3):
    pairs = list(product(range(n), 'ab'))
    return sum(len({x for x, _ in r}) == len(r) == 2 for k in range(len(pairs) + 1) for r in combinations(pairs, k))
