"""ข้อ 10 — 2 ways to the friend's house, then 3.

``check`` writes the number of ways at every crossing; w is the width of the grid."""
from math import comb

PARAMS = {'w': 3}
ANSWER = 6
VARIANTS = [{'w': 4}]


def solve(w=3):
    return comb(2, 1) * comb(w, 1)


def check(w=3):
    ways = {(0, 0): 1}
    for x in range(w + 1):
        for y in range(3):
            if (x, y) != (0, 0):
                before = [(x - 1, y), (x, y - 1)]
                if (x > 1) != (y > 1) and (x < 1 or y < 1):
                    ways[x, y] = 0            # passes beside the house at (1, 1)
                else:
                    ways[x, y] = sum(ways.get(p, 0) for p in before)
    return ways[w, 2]

