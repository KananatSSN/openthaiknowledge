"""ข้อ 30 — With 3, 4, 5, 6 colours in use there are 1, 6, 15, 30 cubes each: 20 + 6 · 15 + 15 · 6 + 30 = 230.

``check`` lists the colourings of a fixed cube and groups them by the 24 turns; k is the number of colours."""
from itertools import product
from math import comb

PARAMS = {'k': 6}
ANSWER = 230
VARIANTS = [{'k': 4}]


def solve(k=6):
    return comb(k, 3) + 6 * comb(k, 4) + 15 * comb(k, 5) + 30 * comb(k, 6)


def check(k=6):
    # faces: 0 top, 1 bottom, 2 north, 3 east, 4 south, 5 west
    spin, tip = (0, 1, 5, 2, 3, 4), (4, 2, 0, 3, 1, 5)
    turns, todo = {(0, 1, 2, 3, 4, 5)}, [(0, 1, 2, 3, 4, 5)]
    while todo:
        t = todo.pop()
        for g in (spin, tip):
            new = tuple(t[i] for i in g)
            if new not in turns:
                turns.add(new)
                todo.append(new)
    assert len(turns) == 24
    touching = [(a, b) for a in range(6) for b in range(a) if {a, b} not in ({0, 1}, {2, 4}, {3, 5})]
    seen, classes = set(), 0
    for c in product(range(k), repeat=6):
        if c not in seen and all(c[a] != c[b] for a, b in touching):
            classes += 1
            seen |= {tuple(c[i] for i in t) for t in turns}
    return classes
