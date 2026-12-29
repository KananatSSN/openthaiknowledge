"""ข้อ 3 — 1 is not a member of B, and A ∩ B = {0}.

``check`` writes the power sets out."""
from itertools import combinations

PARAMS = {'one': False}                         # is 1 a member of B as well
ANSWER = '3'
VARIANTS = [{'one': True}]


def solve(one=False):
    return '1, 2' if one else '3'


def check(one=False):
    A, B = {0, 1}, {0, frozenset({1}), frozenset({0, 1})} | ({1} if one else set())

    def power(s):
        return {frozenset(c) for k in range(len(s) + 1) for c in combinations(list(s), k)}
    truth = (frozenset(A) in power(B), frozenset({1}) in power(A) & power(B), len(power(A & B)) == 2, len(power(A | B)) == 2)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t)
