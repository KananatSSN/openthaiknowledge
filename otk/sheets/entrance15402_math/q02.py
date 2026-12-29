"""ข้อ 2 — The left side is [B ∩ (A ∪ C)]′ = B′ ∪ (A′ ∩ C′). {a, b} is in P(A ∪ B) only; 3 needs only A ⊂ B, and then 4 fails for A ≠ ∅.

``check`` tests all subsets of a 3-element set."""
from itertools import combinations

PARAMS = {'sign': 'and'}                        # B′ ∪ (A′ ∩ C′), or B′ ∩ (A′ ∩ C′)
ANSWER = '2'
VARIANTS = [{'sign': 'other'}]


def solve(sign='and'):
    return '2' if sign == 'and' else '5'


def check(sign='and'):
    U = {0, 1, 2}
    S = [frozenset(c) for k in range(4) for c in combinations(sorted(U), k)]

    def power(a):
        return {b for b in S if b <= a}
    one = all(power(a | b) <= power(a) | power(b) for a in S for b in S if not a & b)
    two = all(U - ((a & b) | (b & c)) <= ((U - b) | ((U - a) & (U - c)) if sign == 'and' else (U - b) & (U - a) & (U - c))
              for a in S for b in S for c in S)
    three = all(a == b for a in S for b in S if not a - b)
    four = all(a | (U - b) == U - b for a in S for b in S if not a & (U - b))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v) or '5'
