"""ข้อ 42 — A has 6 members, P(A) has 64, and ∅, {∅}, {0} are in both: 61 + 3.

``check`` writes the sets out."""
from itertools import combinations

PARAMS = {'one': False}                         # is 1 a member of A as well
ANSWER = 64
VARIANTS = [{'one': True}]


def solve(one=False):
    n, common = (7, 5) if one else (6, 3)
    return 2 ** n + n - 2 * common


def check(one=False):
    e = frozenset()
    A = {e, frozenset({e}), 0, frozenset({0}), frozenset({1}), frozenset({0, 1})} | ({1} if one else set())
    P = {frozenset(c) for k in range(len(A) + 1) for c in combinations(list(A), k)}
    return len((P - A) | (A - P))
