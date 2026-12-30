"""ข้อ 21 — The column of 3 is at the back right, and the front row has height 1.

``check`` counts by the four free piles; f is the front view."""
from itertools import combinations, product

PARAMS = {'f': (2, 1, 3)}
ANSWER = 5
VARIANTS = [{'f': (1, 1, 3)}]


def solve(f=(2, 1, 3)):
    cells = [(0, 0), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)]   # the back row first
    n = 0
    for h in product((1, 2, 3), repeat=8):
        H = dict(zip(cells, h))
        if all(max(H.get((r, c), 0) for r in range(3)) == f[c] for c in range(3)) and all(max(H.get((r, c), 0) for c in range(3)) == (3, 2, 1)[r] for r in range(3)):
            n += 1
    return n


def check(f=(2, 1, 3)):
    # a pile is at most the smaller of its two heights; every view needs one full pile
    side = (3, 2, 1)
    lines = [[(r, c) for c in range(3) if (r, c) != (0, 1)] for r in range(3)] + [[(r, c) for r in range(3) if (r, c) != (0, 1)] for c in range(3)]
    cap = {(r, c): min(side[r], f[c]) for r in range(3) for c in range(3) if (r, c) != (0, 1)}
    need = list(side) + list(f)
    total = 0
    for k in range(7):
        for bad in combinations(range(6), k):    # views that are too low everywhere
            ways = 1
            for cell, m in cap.items():
                top = min([m] + [need[b] - 1 for b in bad if cell in lines[b]])
                ways *= max(top, 0)
            total += (-1) ** k * ways
    return total

