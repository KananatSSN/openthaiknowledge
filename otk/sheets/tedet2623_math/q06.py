"""ข้อ 6 — 2 + 2 + 5 cubes.

``check`` counts layer by layer; k is the height 3 of the tallest pile."""
PARAMS = {'k': 3}
ANSWER = 9
VARIANTS = [{'k': 4}]


def solve(k=3):
    return (1 + k + 1) + 2 + (1 + 1)


def check(k=3):
    piles = {(0, 0): 1, (0, 1): k, (0, 2): 1, (1, 1): 2, (2, 1): 1, (2, 2): 1}
    return sum(h > z for h in piles.values() for z in range(10))

