"""ข้อ 8 — Option 2 has four different first members; the others repeat 0, 2 or 1 with another partner.

The answer lists the functions by number. ``check`` compares pairs of points."""
from itertools import combinations

RELATIONS = (((0, 1), (0, 2), (2, 1), (1, 3)), ((0, 2), (1, 1), (2, 2), (3, 0)), ((1, 1), (2, 0), (2, 3), (3, 1)),
             ((1, 2), (0, 3), (1, 3), (2, 2)))
PARAMS = {'without_last': False}
ANSWER = '2'
VARIANTS = [{'without_last': True}]


def solve(without_last=False):
    rel = [r[:2] if without_last else r for r in RELATIONS]
    return ', '.join(str(i) for i, r in enumerate(rel, 1) if len(dict(r)) == len(r))


def check(without_last=False):
    n = 2 if without_last else 4
    return ', '.join(str(i) for i, r in enumerate(RELATIONS, 1)
                     if not any(p[0] == q[0] for p, q in combinations(r[:n], 2)))
