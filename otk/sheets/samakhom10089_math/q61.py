"""ข้อ 61 — 1 is a root, so {1} ∈ P(A) and {{1}} ∈ P(P(A)); P(B) − B = {∅, {{0}}, B} has 3 members: only statement 1.

``check`` builds the sets; n is the number of members claimed in statement 2."""
from itertools import combinations

PARAMS = {'n': 2}
ANSWER = '1'
VARIANTS = [{'n': 3}]


def solve(n=2):
    # P(B) has 4 members, and {0} is the only one that is also in B
    return '1, 2' if n == 4 - 1 else '1'


def check(n=2):
    def power(s):
        return {frozenset(c) for k in range(len(s) + 1) for c in combinations(s, k)}
    A = {x for x in range(-3, 4) if 2 * x ** 4 + x * x - x - 2 == 0}
    one = frozenset({frozenset({1})}) in power(power(A))
    B = {0, frozenset({0})}
    two = len(power(B) - B) == n
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok)
