"""ข้อ 3 — P(A) = {∅, {1}, {{1}}, A}. Only {1} is also in A, so P(A) − A has 3 members; P(P(A)) has 16. {∅, A} is not a subset of A: choice 4 is wrong.

``claims`` are the 3 and 16. The answer lists the wrong choices. ``check`` builds the sets."""
from itertools import combinations

PARAMS = {'claims': (3, 16)}
ANSWER = (4,)
VARIANTS = [{'claims': (4, 16)}, {'claims': (3, 8)}, {'claims': (2, 4)}]


def solve(claims):
    size = 2 ** 2
    right = (claims[0] == size - 1, claims[1] == 2 ** size, True, False)
    return tuple(i for i, r in enumerate(right, 1) if not r)


def check(claims):
    power = lambda s: {frozenset(c) for k in range(len(s) + 1) for c in combinations(s, k)}
    one = frozenset((1,))
    A = frozenset((1, one))
    P = power(A)
    right = (len(P - A) == claims[0], len(power(P)) == claims[1], frozenset((one,)) in P - A, frozenset((frozenset(), A)) in P)
    return tuple(i for i, r in enumerate(right, 1) if not r)
