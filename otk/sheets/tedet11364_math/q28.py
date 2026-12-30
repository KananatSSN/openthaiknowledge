"""ข้อ 28 — The four higher piles are at the places 1, 3, 5 and 7 of the chain.

``check`` tries all heights; t is the number of piles of three."""
from itertools import combinations, product
from math import comb

PARAMS = {'t': 2}
ANSWER = 6
VARIANTS = [{'t': 1}]


def solve(t=2):
    cells = [(0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0), (3, 0)]
    near = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1
    free = [s for s in combinations(cells, 4) if not any(near(a, b) for a, b in combinations(s, 2))]
    return len(free) * comb(4, t)


def check(t=2):
    cells = [(0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0), (3, 0)]
    n = 0
    for h in product((1, 2, 3), repeat=7):
        if h.count(3) != t or h.count(2) != 4 - t:
            continue
        H = dict(zip(cells, h))
        n += all(H[c] < 2 or H.get((c[0] + a, c[1] + b), 0) < 2 for c in cells for a, b in ((1, 0), (0, 1)))
    return n

