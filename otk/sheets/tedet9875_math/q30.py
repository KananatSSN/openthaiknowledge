"""ข้อ 30 — 24 ways.

``check`` takes the weights out of the box; w is the heaviest weight."""
from itertools import combinations

PARAMS = {'w': 5}
ANSWER = 24
VARIANTS = [{'w': 4}]


def solve(w=5):
    box = [k for k in range(1, w + 1) for _ in range(k)]
    found = set()
    for b in combinations(range(len(box)), 2):
        rest = [box[i] for i in range(len(box)) if i not in b]
        pair = tuple(box[i] for i in b)
        found |= {(t, pair) for t in combinations(rest, 3) if sum(t) == sum(pair)}
    return len(found)


def check(w=5):
    ways = 0
    for b in range(1, w + 1):
        for a in range(1, b + 1):
            for z in range(1, w + 1):
                for y in range(1, z + 1):
                    x = a + b - y - z
                    if 1 <= x <= y:
                        ways += all([a, b, x, y, z].count(k) <= k for k in range(1, w + 1))
    return ways
