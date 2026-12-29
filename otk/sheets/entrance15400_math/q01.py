"""ข้อ 1 — A′ − B′ = A′ ∩ B, which is all of B when A and B are disjoint. For 4 take A inside B: B ⊄ A holds, yet A is a proper subset.

``check`` tests all pairs of subsets of a 3-element set."""
from itertools import combinations

PARAMS = {'disjoint': True}                     # the condition A ∩ B = ∅ in statement 2
ANSWER = '2'
VARIANTS = [{'disjoint': False}]


def solve(disjoint=True):
    return '2' if disjoint else 'ไม่มี'


def check(disjoint=True):
    U = {0, 1, 2}
    S = [set(c) for k in range(4) for c in combinations(sorted(U), k)]
    one = any(p * p == 3 * q * q for q in range(1, 200) for p in range(1, 400))
    two = all((U - a) - (U - b) == b for a in S for b in S if a and b and (not a & b or not disjoint))
    three = all(not a or not b for a in S for b in S if not a & b)
    four = all((not a < b) == (not a <= b or not b <= a) for a in S for b in S)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v) or 'ไม่มี'
