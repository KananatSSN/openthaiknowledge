"""ข้อ 1 — B may be A itself, so n(B) > 4 need not hold; 5 ∈ A ⊂ B; 3 ∈ C takes 3 out of A − C: ไม่ใช่, ใช่, ใช่.

``bound`` is the number in 1.1. A statement is right when it holds for all sets that fit.
``check`` goes through the subsets of {1, …, 6}."""
from itertools import combinations

PARAMS = {'bound': 4}
ANSWER = 'ไม่ใช่, ใช่, ใช่'
VARIANTS = [{'bound': 2}, {'bound': 3}]


def solve(bound=4):
    return ', '.join(('ใช่' if bound < 3 else 'ไม่ใช่', 'ใช่', 'ใช่'))


def check(bound=4):
    subsets = [set(c) for k in range(7) for c in combinations(range(1, 7), k)]
    A = {1, 3, 5}
    B = [s for s in subsets if A <= s]
    C = [s for s in subsets if 3 in s]
    true = (all(len(b) > bound for b in B), all(5 in b for b in B), all(3 not in A - c for c in C))
    return ', '.join('ใช่' if t else 'ไม่ใช่' for t in true)
