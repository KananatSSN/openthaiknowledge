"""ข้อ 30 — The lower layer can be split in 7 ways; the upper has 2 cubes, or 3 in a corner.

``check`` places the blocks one by one; g is the lower layer."""
from itertools import combinations, product

PARAMS = {'g': ((0, 0), (1, 0), (1, 1), (1, 2), (2, 1))}
ANSWER = 28
VARIANTS = [{'g': ((1, 0), (1, 1), (1, 2), (2, 1))}]


def solve(g=((0, 0), (1, 0), (1, 1), (1, 2), (2, 1))):
    def split(cells):
        if not cells:
            return 1
        (r, c), *rest = sorted(cells)
        total = split(rest)
        for other in ((r, c + 1), (r + 1, c)):
            if other in rest:
                total += split([x for x in rest if x != other])
        return total


    return split(g) * (split([(1, 2), (2, 1)]) + split([(1, 1), (1, 2), (2, 1)]))


def check(g=((0, 0), (1, 0), (1, 1), (1, 2), (2, 1))):
    def pairs(cells):
        joined = [p for p in combinations(cells, 2) if abs(p[0][0] - p[1][0]) + abs(p[0][1] - p[1][1]) == 1]
        return sum(len({x for p in some for x in p}) == 2 * k for k in range(len(joined) + 1) for some in combinations(joined, k))


    total = 0
    for heights in product((1, 2), repeat=len(g)):
        front = [max((h for (r, c), h in zip(g, heights) if c == k), default=0) for k in range(3)]
        side = [max((h for (r, c), h in zip(g, heights) if r == k), default=1) for k in (2, 1, 0)]
        if front == [1, 2, 2] and side == [2, 2, 1]:
            total += pairs(g) * pairs([x for x, h in zip(g, heights) if h == 2])
    return total
