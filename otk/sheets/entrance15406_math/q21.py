"""ข้อ 21 — 1 fails when A and B share members, 2 when they share none, 3 is a finite set, and the members of A ∪ B are not the sets A and B.

``check`` tests all pairs of subsets of a 3-element set."""
from itertools import combinations

PARAMS = {'word': 'less'}                       # n(A − B) < n(A), or ≤
ANSWER = '5'
VARIANTS = [{'word': 'at most'}]


def solve(word='less'):
    return '5' if word == 'less' else '2'


def check(word='less'):
    S = [frozenset(c) for k in range(4) for c in combinations(range(3), k)]
    P = [(a, b) for a in S for b in S]
    count = [sum(1 for x in a | b for y in a & b) for a, b in P]
    t = (all(len(a | b) == len(a) + len(b) for a, b in P), all(len(a - b) < len(a) or (word == 'at most' and len(a - b) == len(a)) for a, b in P),
         min(count) > 9, all(all(x in (a, b) for x in a | b) for a, b in P))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or '5'
