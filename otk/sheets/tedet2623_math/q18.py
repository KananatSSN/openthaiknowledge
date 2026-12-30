"""ข้อ 18 — 974, 972, 947.

``check`` runs down through the three-digit numbers; c lists the cards."""
from itertools import permutations

PARAMS = {'c': (2, 4, 7, 9)}
ANSWER = 947
VARIANTS = [{'c': (2, 5, 7, 8)}]


def solve(c=(2, 4, 7, 9)):
    return sorted((100 * a + 10 * b + d for a, b, d in permutations(c, 3)), reverse=True)[2]


def check(c=(2, 4, 7, 9)):
    found = [v for v in range(999, 99, -1) if len(set(str(v))) == 3 and all(int(ch) in c for ch in str(v))]
    return found[2]

