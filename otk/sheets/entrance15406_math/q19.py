"""ข้อ 19 — 2ᵐ = 2ⁿ gives m = n. {1} and {2} are against 1, A = B is against 2, and 25 is no power of 2.

``check`` tests all pairs of subsets of a 4-element set."""
from itertools import combinations

PARAMS = {'n': 25}
ANSWER = '4'
VARIANTS = [{'n': 16}]


def solve(n=25):
    return '4' if n & (n - 1) else '3, 4'


def check(n=25):
    S = [frozenset(c) for k in range(5) for c in combinations(range(4), k)]
    size = {a: sum(b <= a for b in S) for a in S}
    P = [(a, b) for a in S for b in S]
    t = (all(a <= b <= a for a, b in P if size[a] == size[b]), all(size[a] < size[b] for a, b in P if a <= b),
         n in size.values(), all(len(a) == len(b) for a, b in P if size[a] == size[b]))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or '5'
