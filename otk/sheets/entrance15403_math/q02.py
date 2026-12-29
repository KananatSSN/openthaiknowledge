"""ข้อ 2 — [A × B] ∩ [B × C] = (A ∩ B) × (B ∩ C) = A × B, not A × C. The others hold.

``check`` tests all chains of non-empty subsets of a 4-element set."""
from itertools import combinations

PARAMS = {'second': 'B'}                        # A × (B ∩ C) in statement 3, or A × (B ∪ C)
ANSWER = '3'
VARIANTS = [{'second': 'C'}]


def solve(second='B'):
    return '3' if second == 'B' else 'ไม่มี'


def check(second='B'):
    U = set(range(4))
    S = [set(c) for k in range(1, 5) for c in combinations(range(4), k)]

    def times(p, q):
        return {(x, y) for x in p for y in q}
    good = [True] * 4
    for a in S:
        for b in S:
            for c in S:
                if a < b < c:
                    t = ((a | b | c) & (a & b) & (U - (a - b)) == a, (b & c) | (c - (a | b)) == a | b | c,
                         times(a, b & c if second == 'B' else b | c) & times(a | b, c) == times(a, c),
                         (U - ((a & c) - b)) & a == (a & b) | (a & c))
                    good = [g and v for g, v in zip(good, t)]
    return ', '.join(str(i) for i, g in enumerate(good, 1) if not g) or 'ไม่มี'
