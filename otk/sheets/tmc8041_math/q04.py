"""ข้อ 4 — P(A) = {∅}, P(B) = {∅, {∅}} and P(P(A)) = {∅, {∅}}: statements 1 and 3 hold.

``check`` builds the sets; b is the number of elements of B (∅, then {∅})."""
from itertools import combinations

PARAMS = {'empty': False}
ANSWER = 2
VARIANTS = [{'empty': True}]


def solve(empty=False):
    # with B = ∅ as well: 1, 2, 3 hold and P(P(A)) − P(B) = {{∅}}
    return 3 if empty else 2


def check(empty=False):
    def power(s):
        return frozenset(frozenset(c) for n in range(len(s) + 1) for c in combinations(s, n))
    nothing = frozenset()
    A, B = nothing, nothing if empty else frozenset([nothing])
    return sum((nothing in power(A) - A, nothing in power(B) - B, nothing in power(A) & power(B), nothing in power(power(A)) - power(B)))
