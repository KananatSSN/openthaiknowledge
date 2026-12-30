"""ข้อ 5 — 3 pairs and 1 pair.

``check`` lists the pairs; h is the number of horizontal lines."""
from itertools import combinations

PARAMS = {'h': 3}
ANSWER = 4
VARIANTS = [{'h': 4}]


def solve(h=3):
    return h * (h - 1) // 2 + 1


def check(h=3):
    lines = ['h'] * h + ['v'] * 2
    return sum(a == b for a, b in combinations(lines, 2))

