"""ข้อ 1 — 864, 860, 846.

``check`` runs down through the three-digit numbers; c lists the cards."""
from itertools import permutations

PARAMS = {'c': (4, 6, 0, 8)}
ANSWER = 846
VARIANTS = [{'c': (5, 6, 0, 8)}]


def solve(c=(4, 6, 0, 8)):
    return sorted((100 * a + 10 * b + d for a, b, d in permutations(c, 3) if a), reverse=True)[2]


def check(c=(4, 6, 0, 8)):
    found = [v for v in range(999, 99, -1) if len(set(str(v))) == 3 and all(int(ch) in c for ch in str(v))]
    return found[2]

