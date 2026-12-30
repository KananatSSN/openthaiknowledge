"""ข้อ 28 — The weights 3 and 6.

``check`` compares the weights for every pair; r lists the right side of scale B."""
from itertools import combinations

PARAMS = {'r': (1, 2, 6)}
ANSWER = 9
VARIANTS = [{'r': (1, 2, 5)}]


def solve(r=(1, 2, 6)):
    good = [p for p in combinations(range(1, 9), 2) if len({1, 2, 3} & set(p)) == len({4, 5, 6} & set(p)) and len({3, 7, 8} & set(p)) == len(set(r) & set(p))]
    assert len(good) == 1
    return sum(good[0])


def check(r=(1, 2, 6)):
    sums = set()
    for x in range(1, 9):
        for y in range(x + 1, 9):
            w = [0] + [5 if k in (x, y) else 3 for k in range(1, 9)]
            if w[1] + w[2] + w[3] == w[4] + w[5] + w[6] and w[3] + w[7] + w[8] == sum(w[k] for k in r):
                sums.add(x + y)
    assert len(sums) == 1
    return sums.pop()

