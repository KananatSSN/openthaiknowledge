"""ข้อ 14 — 13 cubes on the ground and 1 + 2 + 1 above them.

``check`` builds each row with the smallest number; c and h list the cells and the heights."""
from itertools import combinations_with_replacement

PARAMS = {'c': (1, 3, 5, 3, 1), 'h': (1, 2, 3, 2, 1)}
ANSWER = 17
VARIANTS = [{'c': (1, 3, 5, 3, 1), 'h': (1, 3, 4, 3, 1)}]


def solve(c=(1, 3, 5, 3, 1), h=(1, 2, 3, 2, 1)):
    return sum(c) + sum(h) - len(h)


def check(c=(1, 3, 5, 3, 1), h=(1, 2, 3, 2, 1)):
    total = 0
    for cells, top in zip(c, h):
        total += min(sum(t) for t in combinations_with_replacement(range(1, top + 1), cells) if max(t) == top)
    return total

