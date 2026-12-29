"""ข้อ 4 — A ∪ (A ∩ B ∩ C) = A, and A − (A ∩ B) = A − B. The left side is C′ in 1, C in 2 and A − B in 3.

``check`` tests all subsets of a 3-element set."""
from itertools import combinations

PARAMS = {'right': 'C'}                         # the right-hand side of statement 1: C, or its complement
ANSWER = '4'
VARIANTS = [{'right': 'complement'}]


def solve(right='C'):
    return '4' if right == 'C' else '1, 4'


def check(right='C'):
    U = {0, 1, 2}
    S = [set(c) for k in range(4) for c in combinations(sorted(U), k)]

    def left(a, b, c):
        return (a - c) | (b - c) | ((U - a) & (U - b) & c)
    t = (all(left(U, U, c) == (c if right == 'C' else U - c) for c in S), all(left(set(), set(), c) == U - c for c in S),
         all((a & (a | b | c)) & ((U - a) | (U - b)) == U - b for a in S for b in S for c in S),
         all((a | (a & b & c)) - (a & b) == a - b for a in S for b in S for c in S))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
