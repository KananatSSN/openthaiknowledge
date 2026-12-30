"""ข้อ 15 — Each place holds at most the smaller of its two heights: 2 + 1 + 2 with the side height 2 (twice) and 1 + 1 + 1 with 1: 13.

``check`` tries all heights; side are the heights seen from the side."""
from itertools import product

PARAMS = {'side': (1, 2, 2)}
ANSWER = 13
VARIANTS = [{'side': (1, 1, 2)}]


def solve(side=(1, 2, 2)):
    return sum(min(a, b) for a in (2, 1, 2) for b in side)


def check(side=(1, 2, 2)):
    best = 0
    for h in product(range(3), repeat=9):
        rows = [h[0:3], h[3:6], h[6:9]]
        if tuple(max(c) for c in zip(*rows)) == (2, 1, 2) and tuple(max(r) for r in rows) == tuple(side):
            best = max(best, sum(h))
    return best

