"""ข้อ 19 — 7 is an ordered sum of 1s, 2s and 3s in 44 ways, 22 of them with at most four parts.

``solve`` counts by the number of jumps; ``check`` lists the rows of jumps."""
from itertools import product

PARAMS = {'far': 7}
ANSWER = 0.5
VARIANTS = [{'far': 6}]


def solve(far=7):
    ways = {0: 1}
    total = short = 0
    for jump in range(1, far + 1):
        new = {}
        for d, w in ways.items():
            for s in (1, 2, 3):
                new[d + s] = new.get(d + s, 0) + w
        ways = new
        total += ways.get(far, 0)
        short += ways.get(far, 0) if jump <= 4 else 0
    return short / total


def check(far=7):
    n = [sum(sum(r) == far for r in product((1, 2, 3), repeat=k)) for k in range(1, far + 1)]
    return sum(n[:4]) / sum(n)
