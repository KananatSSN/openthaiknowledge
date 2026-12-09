"""ข้อ 3 — seven hexagons (one centre, six round it), three shaded, counted up to rotation and reflection: Burnside over the 12
symmetries of the ring gives 6.

The answer is the count. ``k`` is the number shaded. ``solve`` uses Burnside's lemma; ``check`` lists every choice and keeps one form
of each orbit.
"""

from itertools import combinations
from math import comb

PARAMS = {"k": 3}
ANSWER = 6
VARIANTS = [{"k": 1}, {"k": 2}, {"k": 5}]


def _group():
    g = []
    for r in range(6):
        g.append(tuple([0] + [1 + (i + r) % 6 for i in range(6)]))
        g.append(tuple([0] + [1 + (r - i) % 6 for i in range(6)]))
    return g


def solve(k=3):
    total = 0
    for perm in _group():
        seen, cycles = set(), []
        for i in range(7):
            if i not in seen:
                n, j = 0, i
                while j not in seen:
                    seen.add(j)
                    j = perm[j]
                    n += 1
                cycles.append(n)
        ways = [1] + [0] * k                       # choose whole cycles adding to k
        for c in cycles:
            for s in range(k, c - 1, -1):
                ways[s] += ways[s - c]
        total += ways[k]
    return total // 12


def check(k=3):
    forms = {min(tuple(sorted(p[i] for i in s)) for p in _group()) for s in combinations(range(7), k)}
    assert len(forms) <= comb(7, k)
    return len(forms)
