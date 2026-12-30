"""ข้อ 19 — 3 colours on top, then 2 · 1 · 1 · 1.

``check`` colours part by part; c is the number of colours."""
from itertools import product

PARAMS = {'c': 3}
ANSWER = 6
VARIANTS = [{'c': 4}]


def solve(c=3):
    return sum(all(t != x for x in p) and all(a != b for a, b in zip(p, p[1:])) for t in range(c) for p in product(range(c), repeat=4))


def check(c=3):
    return c * (c - 1) * (c - 2) ** 3

