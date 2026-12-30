"""ข้อ 41 — {1, 2} ∪ {2, 3} = {1, 2, 3} is missing from option 4.

``check`` tests intersections and unions of all subfamilies; add puts {1, 2, 3} into option 4 and takes {1, 2} out of option 3."""
from itertools import combinations

PARAMS = {'add': False}
ANSWER = '4'
VARIANTS = [{'add': True}]


def solve(add=False):
    return '3' if add else '4'


def check(add=False):
    X = frozenset({1, 2, 3, 4})
    families = {'1': [{1}], '2': [{1, 2}], '3': [{1}, {2}] + ([] if add else [{1, 2}]),
                '4': [{1, 2}, {2, 3}, {2}] + ([{1, 2, 3}] if add else [])}
    bad = []
    for name, sets in families.items():
        T = {frozenset(), X} | {frozenset(s) for s in sets}
        ok = True
        for k in range(1, len(T) + 1):
            for G in combinations(T, k):
                ok &= frozenset().union(*G) in T and X.intersection(*G) in T
        if not ok:
            bad.append(name)
    return ', '.join(bad)
