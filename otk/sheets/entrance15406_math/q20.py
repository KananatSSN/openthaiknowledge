"""ข้อ 20 — A ∪ B = B means A ⊂ B, so B′ ⊂ A′. In 1 the left side is B′ and the right side ∅; ∅ is no member in 3; in 4 the set on the right is A ∪ B, which holds A ∩ B.

``check`` tests all subsets of a 3-element set."""
from itertools import combinations

PARAMS = {'third': '{∅}'}                       # the last member of the set in 3
ANSWER = '2'
VARIANTS = [{'third': '∅'}]


def solve(third='{∅}'):
    return '2' if third == '{∅}' else '2, 3'


def check(third='{∅}'):
    U = {0, 1, 2}
    S = [set(c) for k in range(4) for c in combinations(range(3), k)]
    e = frozenset()
    P = [(a, b) for a in S for b in S]
    t = (all(U - ((a & b) | b) == b - a for a, b in P if a & b == b), all(U - b <= U - a for a, b in P if a | b == b),
         e in {0, frozenset({1}), frozenset({e}) if third == '{∅}' else e}, all(not a & b <= a | (b - (a & b)) for a, b in P))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or '5'
