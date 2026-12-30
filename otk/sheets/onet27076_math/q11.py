"""ข้อ 11 — The heights from the front are 1, 2, 1. Two more cubes give 1, 2, 2 when both lie on the two right columns; 2, 2, 1 and 1, 3, 1 would leave one cube over and 2, 3, 2 needs three. The answer is the option number.

``check`` puts the cubes on in every way; right are the heights of the right columns from front to back."""
from itertools import product

PARAMS = {'right': (1, 1)}
ANSWER = 2
VARIANTS = [{'right': (1, 2)}]


def solve(right=(1, 1)):
    options = ((2, 2, 1), (1, 2, 2), (1, 3, 1), (2, 3, 2))
    cols = [(1,), (2,), tuple(right)]

    def fits(view):
        low = sum(max(v - max(c), 0) for v, c in zip(view, cols))
        room = sum(v - h for v, c in zip(view, cols) for h in c)
        return all(v >= max(c) for v, c in zip(view, cols)) and low <= 2 <= room
    good = [k for k, v in enumerate(options, 1) if fits(v)]
    return good[0] if len(good) == 1 else tuple(good)


def check(right=(1, 1)):
    good = set()
    for add in product(range(4), repeat=2):
        h = [1, 2, *right]
        for i in add:
            h[i] += 1
        view = (h[0], h[1], max(h[2:]))
        if view in ((2, 2, 1), (1, 2, 2), (1, 3, 1), (2, 3, 2)):
            good.add(((2, 2, 1), (1, 2, 2), (1, 3, 1), (2, 3, 2)).index(view) + 1)
    return good.pop() if len(good) == 1 else tuple(sorted(good))

