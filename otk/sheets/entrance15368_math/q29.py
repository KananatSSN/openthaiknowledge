"""ข้อ 29 — P(A) has 16 members; ∅, {∅} and {0, {0, 1}} of B are among them, {0, {1}} is not.

``check`` writes the power set out."""
from itertools import combinations

PARAMS = {'pair': (0, 1)}                       # the inner set that is a member of A
ANSWER = 13
VARIANTS = [{'pair': (0, 2)}, {'pair': (1,)}]


def solve(pair=(0, 1)):
    # B holds {0, {0, 1}} and {0, {1}}: each counts only if the inner set is in A
    return 2 ** 4 - 2 - sum(set(pair) == s for s in ({0, 1}, {1}))


def check(pair=(0, 1)):
    f = frozenset
    A = [f(), 0, 1, f(pair)]
    P = {f(c) for k in range(5) for c in combinations(A, k)}
    B = {f(), f({f()}), f({0, f({0, 1})}), f({0, f({1})})}
    return len(P - B)
