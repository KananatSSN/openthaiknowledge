"""ข้อ 23 — Two ways there and back, and the longest way last.

``check`` tries the orders; d lists the lengths."""
from itertools import permutations

PARAMS = {'d': (3, 2, 4)}
ANSWER = 14
VARIANTS = [{'d': (3, 5, 4)}]


def solve(d=(3, 2, 4)):
    return 2 * sum(d) - max(d)


def check(d=(3, 2, 4)):
    best = None
    for order in permutations(d):
        way, out = 0, 0
        for v in order:
            way += out + v                       # back from the last food, then to the next
            out = v
        best = way if best is None else min(best, way)
    return best

