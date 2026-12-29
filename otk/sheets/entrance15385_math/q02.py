"""ข้อ 2 — the other four members are free: 2⁴.

``check`` lists the subsets of A."""
from itertools import combinations

PARAMS = {'A': 'abcdef', 'B': 'ab'}
ANSWER = 16
VARIANTS = [{'A': 'abcd'}, {'B': 'abc'}]


def solve(A='abcdef', B='ab'):
    return 2 ** (len(A) - len(B))


def check(A='abcdef', B='ab'):
    return sum(set(B) <= set(c) for k in range(len(A) + 1) for c in combinations(A, k))
