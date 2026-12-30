"""ข้อ 18 — 8,731.

``check`` goes down from the largest number; c lists the cards."""
from itertools import permutations

PARAMS = {'c': (1, 3, 6, 7, 8)}
ANSWER = 873
VARIANTS = [{'c': (1, 3, 6, 9, 8)}]


def solve(c=(1, 3, 6, 7, 8)):
    return max(1000 * w + 100 * x + 10 * y + z for w, x, y, z in permutations(c, 4) if z % 2 and x * y % 2) // 10


def check(c=(1, 3, 6, 7, 8)):
    for n in range(9999, 999, -1):
        d = [int(x) for x in str(n)]
        if len(set(d)) == 4 and set(d) <= set(c) and d[3] in (1, 3, 5, 7, 9) and d[1] in (1, 3, 5, 7, 9) and d[2] in (1, 3, 5, 7, 9):
            return int(str(n)[:3])
    return None

