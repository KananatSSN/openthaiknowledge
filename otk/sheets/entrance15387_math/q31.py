"""ข้อ 31 — 2⁵ sets hold 1 and not 7; the rest of A adds to at most 5: ∅, 2, 3, 4, 5 and {2, 3}.

``check`` lists the subsets of S."""
from itertools import combinations

PARAMS = {'top': 6}
ANSWER = '32, 6'
VARIANTS = [{'top': 5}, {'top': 7}]


def solve(top=6):
    singles = max(0, min(6, top - 1) - 1)
    pairs = sum(a + b <= top - 1 for a in range(2, 7) for b in range(a + 1, 7))
    return f'32, {1 + singles + pairs}'


def check(top=6):
    X = [c for k in range(8) for c in combinations(range(1, 8), k) if 1 in c and 7 not in c]
    return f'{len(X)}, {sum(sum(c) <= top for c in X)}'
