"""ข้อ 26 — (70 + 4 + 6 + 24) ÷ 8.

``check`` lists all choices and keeps one of each kind; k is the 4 parts."""
from itertools import combinations
from math import comb

PARAMS = {'k': 4}
ANSWER = 13
VARIANTS = [{'k': 3}]


def solve(k=4):
    def turn(step):
        size = 8 // step                 # parts that go round together
        return comb(step, k // size) if k % size == 0 else 0
    fixed = comb(8, k) + 2 * turn(2) + turn(4) + 4 * turn(4)
    return fixed // 8


def check(k=4):
    def kinds(t):
        # the parts are numbered round the centre; turning adds 2, folding over swaps the order
        for s in range(0, 8, 2):
            yield tuple(sorted((v + s) % 8 for v in t))
            yield tuple(sorted((s + 7 - v) % 8 for v in t))
    return len({min(kinds(t)) for t in combinations(range(8), k)})

