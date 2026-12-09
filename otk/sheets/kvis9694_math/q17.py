"""ข้อ 3.3.1 — steps of 1 m east or west, 7 steps, ending 3 m from the castle: 5 one way and 2 the other, either direction: 2·C(7, 2) = 42.

The answer is the count. ``check`` runs a position count step by step.
"""

from math import comb

PARAMS = {"steps": 7, "dist": 3}
ANSWER = 42
VARIANTS = [{"dist": 1}, {"steps": 10, "dist": 4}, {"dist": 7}]


def solve(steps=7, dist=3):
    if (steps - dist) % 2:
        return 0
    return 2 * comb(steps, (steps - dist) // 2) if dist else comb(steps, steps // 2)


def check(steps=7, dist=3):
    pos = {0: 1}
    for _ in range(steps):
        nxt = {}
        for x, c in pos.items():
            for d in (1, -1):
                nxt[x + d] = nxt.get(x + d, 0) + c
        pos = nxt
    return sum(c for x, c in pos.items() if abs(x) == dist)
