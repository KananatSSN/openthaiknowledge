"""ข้อ 9 — ก A ∩ B = {1, 2}; ข ∅ is in P(A − B) but never in P(A) − P(B).

``check`` writes the power sets out."""
from itertools import combinations

PARAMS = {'B': (1, 2, 4)}
ANSWER = 'ก'
VARIANTS = [{'B': (1, 3, 4)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(B=(1, 2, 4)):
    return _label(1 in B and 2 in B, False)


def check(B=(1, 2, 4)):
    def P(s):
        return {frozenset(c) for k in range(len(s) + 1) for c in combinations(sorted(s), k)}
    A, B = {1, 2, 3}, set(B)
    return _label(frozenset({1, 2}) in P(A & B), P(A - B) == P(A) - P(B))
