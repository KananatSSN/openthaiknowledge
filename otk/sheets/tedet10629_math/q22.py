"""ข้อ 22 — 14, 12, 11, 10, 9.

``check`` builds the sums weight by weight; w lists the weights."""
from itertools import product

PARAMS = {'w': (2, 3, 9)}
ANSWER = 9
VARIANTS = [{'w': (2, 3, 8)}]


def solve(w=(2, 3, 9)):
    return sorted({sum(a * b for a, b in zip(w, t)) for t in product((-1, 0, 1), repeat=3)}, reverse=True)[4]


def check(w=(2, 3, 9)):
    sums = {0}
    for x in w:
        sums = {y + s for y in sums for s in (-x, 0, x)}
    for _ in range(4):
        sums.discard(max(sums))
    return max(sums)

