"""ข้อ 18 — 19 at most and 12 at least.

``check`` tries all heights; s is the side view."""
from itertools import product

PARAMS = {'s': (2, 3, 3)}
ANSWER = 7
VARIANTS = [{'s': (2, 3, 2)}]


def solve(s=(2, 3, 3)):
    cells = (2, 2, 3)                            # the front row first
    return sum((c - 1) * (h - 1) for c, h in zip(cells, s))


def check(s=(2, 3, 3)):
    size = []
    for c, h in zip((2, 2, 3), s):
        size.append([sum(p) for p in product(range(1, h + 1), repeat=c) if max(p) == h])
    totals = {a + b + c for a in size[0] for b in size[1] for c in size[2]}
    return max(totals) - min(totals)

