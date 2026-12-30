"""ข้อ 2 — 1 + 8 = 4 + 5.

``check`` lays the cards in all orders; c lists the cards."""
from itertools import combinations, permutations

PARAMS = {'c': (1, 3, 4, 5, 8)}
ANSWER = 3
VARIANTS = [{'c': (1, 3, 4, 6, 8)}]


def solve(c=(1, 3, 4, 5, 8)):
    out = {v for v in c if (sum(c) - v) % 2 == 0 and any(2 * (a + b) == sum(c) - v for a, b in combinations([x for x in c if x != v], 2))}
    return out.pop() if len(out) == 1 else None


def check(c=(1, 3, 4, 5, 8)):
    found = {e for a, b, d, f, e in permutations(c) if a + b == d + f}
    return found.pop() if len(found) == 1 else None

