"""ข้อ 36 — 35 diagonals, 5 of them through the centre: 30/35.

``check`` lists the chords."""
from itertools import combinations

PARAMS = {'n': 10}
ANSWER = 6 / 7
VARIANTS = [{'n': 8}]


def solve(n=10):
    d = n * (n - 3) / 2
    return (d - n / 2) / d


def check(n=10):
    c = [b - a for a, b in combinations(range(n), 2) if b - a not in (1, n - 1)]
    return sum(k != n / 2 for k in c) / len(c)
