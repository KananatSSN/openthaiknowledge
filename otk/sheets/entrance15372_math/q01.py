"""ข้อ 1 — 32 subsets, of which ∅, {0} and {0, 1} are members of A.

``check`` writes the power set out."""
from itertools import combinations

PARAMS = {'A': ((), 0, 1, (0,), (0, 1))}        # sets are written as tuples
ANSWER = 29
VARIANTS = [{'A': ((), 0, 1, (0,))}, {'A': (0, 1, (0,), (0, 1), (2,))}]


def solve(A=((), 0, 1, (0,), (0, 1))):
    return 2 ** len(A) - sum(isinstance(m, tuple) and all(x in A for x in m) for m in A)


def check(A=((), 0, 1, (0,), (0, 1))):
    def frozen(m):
        return frozenset(m) if isinstance(m, tuple) else m
    B = {frozen(m) for m in A}
    return len({frozenset(c) for k in range(len(B) + 1) for c in combinations(B, k)} - B)
