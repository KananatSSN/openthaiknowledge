"""ข้อ 26 — A member of both A and B is not in A − B. The power set always has ∅; B ∩ C = A ∩ B lies in A; (A − B)′ = A′ ∪ B = A′ ∪ (A ∩ B).

``check`` tests all subsets of a 3-element set."""
from itertools import combinations

PARAMS = {'minus': 'B'}                         # A ∩ B ⊂ A − B, or A ∩ B ⊂ A − B′
ANSWER = '2'
VARIANTS = [{'minus': "B'"}]


def solve(minus='B'):
    return '2' if minus == 'B' else 'ไม่มี'


def check(minus='B'):
    U = {0, 1, 2}
    S = [frozenset(c) for k in range(4) for c in combinations(sorted(U), k)]

    def power(a):
        return {b for b in S if b <= a}
    t = (len(power(frozenset())) > 0, all(a & b <= (a - b if minus == 'B' else a - (U - b)) for a in S for b in S), all(len(power(a)) == 2 ** len(a) for a in S),
         all(b & c <= a for a in S for b in S for c in S if a & b == b & c), all(U - (a - b) == (U - a) | (a & b) for a in S for b in S))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
