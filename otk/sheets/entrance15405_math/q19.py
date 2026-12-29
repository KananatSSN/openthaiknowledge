"""ข้อ 19 — The three parts make A ∪ B = (A′ ∩ B′)′.

``check`` tests all pairs of subsets of a 3-element set."""
from itertools import combinations

PARAMS = {'both': True}                         # with the part A ∩ B, or without it
ANSWER = '4'
VARIANTS = [{'both': False}]


def solve(both=True):
    return '4' if both else '5'


def check(both=True):
    U = {0, 1, 2}
    S = [set(c) for k in range(4) for c in combinations(range(3), k)]
    ok = {'1', '2', '3', '4'}
    for a in S:
        for b in S:
            x = (a - b) | (b - a) | ((a & b) if both else set())
            for i, o in enumerate((a & b, U - ((U - a) | (U - b)), a, U - ((U - a) & (U - b))), 1):
                if o != x:
                    ok.discard(str(i))
    return ', '.join(sorted(ok)) or '5'
