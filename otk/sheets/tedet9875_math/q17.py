"""ข้อ 17 — 444, 344, 448 and 348.

``check`` takes three boards that meet in a corner; b lists the boards."""
from itertools import combinations, combinations_with_replacement

PARAMS = {'b': [(3, 4), (4, 4), (4, 8), (3, 8)]}
ANSWER = 4
VARIANTS = [{'b': [(3, 4), (4, 4), (4, 8)]}]


def solve(b=[(3, 4), (4, 4), (4, 8), (3, 8)]):
    b = {tuple(x) for x in b}
    return sum(all(p in b for p in combinations(d, 2)) for d in combinations_with_replacement((3, 4, 8), 3))


def check(b=[(3, 4), (4, 4), (4, 8), (3, 8)]):
    boxes = set()
    for p in b:
        for q in b:
            for r in b:
                for x, y in (p, p[::-1]):
                    for u, z in (q, q[::-1]):
                        if u == y and sorted((x, z)) == sorted(r):
                            boxes.add(tuple(sorted((x, y, z))))
    return len(boxes)

