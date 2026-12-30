"""ข้อ 22 — Places 4 and 9.

``check`` compares with the pattern of every group; w is the row (c round, d diamond, s square)."""
from itertools import combinations

PARAMS = {'w': 'ccdcccdsscds'}
ANSWER = 13
VARIANTS = [{'w': 'ccssccddccds'}]


def solve(w='ccdcccdsscds'):
    found = set()
    for a, b in combinations(range(12), 2):
        v = list(w)
        v[a], v[b] = v[b], v[a]
        if w[a] != w[b] and v[:4] == v[4:8] == v[8:]:
            found.add(a + b + 2)
    return found.pop() if len(found) == 1 else None


def check(w='ccdcccdsscds'):
    good = ''.join(max('cds', key=w[k::4].count) for k in range(4)) * 3
    wrong = [k + 1 for k in range(12) if w[k] != good[k]]
    return sum(wrong) if len(wrong) == 2 else None

