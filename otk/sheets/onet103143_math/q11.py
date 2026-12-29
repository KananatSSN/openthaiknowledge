"""ข้อ 11 — In option 4 the first members 1, 2, 3, 4 are all different; each other option repeats one with another partner.

The answer lists the functions by number. ``check`` compares pairs of points."""
from itertools import combinations

RELATIONS = (((1, 2), (2, 3), (3, 2), (2, 4)), ((1, 2), (2, 3), (3, 1), (3, 3)), ((1, 3), (1, 2), (1, 1), (1, 4)),
             ((1, 3), (2, 1), (3, 3), (4, 1)))
PARAMS = {'swap': False}
ANSWER = '4'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    rel = [[(y, x) if swap else (x, y) for x, y in r] for r in RELATIONS]
    return ', '.join(str(i) for i, r in enumerate(rel, 1) if len({x for x, _ in r}) == len(set(r))) or 'ไม่มี'


def check(swap=False):
    first = 1 if swap else 0
    return ', '.join(str(i) for i, r in enumerate(RELATIONS, 1)
                     if not any(p[first] == q[first] and p != q for p, q in combinations(r, 2))) or 'ไม่มี'
