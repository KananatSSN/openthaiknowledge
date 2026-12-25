"""ข้อ 27 — a row has 64 patterns with 192 people in all; leaving out the empty one and three with one person gives 189.

``rows`` is the 60. ``solve`` takes the fullest patterns by size; ``check`` lists the patterns."""
from itertools import product
from math import comb

PARAMS = {'rows': 60}
ANSWER = 189
VARIANTS = [{'rows': 57}, {'rows': 10}, {'rows': 64}]


def solve(rows):
    total = 0
    for people in range(6, -1, -1):
        take = min(rows, comb(6, people))
        total += take * people
        rows -= take
    return total


def check(rows):
    sizes = sorted(sum(p) for p in product((0, 1), repeat=6))
    return sum(sizes[len(sizes) - rows:])
