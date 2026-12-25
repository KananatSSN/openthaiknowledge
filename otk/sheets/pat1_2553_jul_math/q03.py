"""ข้อ 3 — P(A) has 8 members, and ∅ and {∅} are both among them, so P(A) − {∅, {∅}} has 6. ∅ is not left in 3. In 4 all of ∅, {∅} and {{∅}} are
subsets of A: right.

A holds the first ``k`` of ∅, {∅}, {∅, {∅}}, … (each the set of those before it). The answer lists the right choices. ``check``
builds the sets."""
from itertools import combinations

PARAMS = {'k': 3}
ANSWER = (4,)
VARIANTS = [{'k': 4}, {'k': 1}, {'k': 2}]


def solve(k):
    n = 2 ** k
    return tuple(i for i, r in enumerate((n == 16, n - 2 == 7, False, k >= 2), 1) if r)


def check(k):
    F = frozenset
    chain = [F()]
    while len(chain) < max(k, 3):
        chain.append(F(chain))
    A = F(chain[:k])
    P = {F(c) for j in range(k + 1) for c in combinations(A, j)}
    empty, one = F(), F((F(),))
    left = P - {empty, one}
    right = (len(P) == 16, len(left) == 7, {empty, F((empty, one))} <= left, {empty, one, F((one,))} <= P)
    return tuple(i for i, r in enumerate(right, 1) if r)
