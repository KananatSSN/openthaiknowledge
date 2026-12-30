"""ข้อ 26 — 125 cubes at most, and 25 + 5 · 4 = 45 at least.

``check`` looks for the fewest full piles; n is the 5."""
from itertools import combinations

PARAMS = {'n': 5}
ANSWER = 80
VARIANTS = [{'n': 4}]


def solve(n=5):
    return n ** 3 - (n * n + n * (n - 1))


def check(n=5):
    cells = [(r, c) for r in range(n) for c in range(n)]
    # every pile has at least one cube; every row and every column needs a full pile
    k = 1
    while not any(len({r for r, _ in s}) == n == len({c for _, c in s}) for s in combinations(cells, k)):
        k += 1
    least = sum(1 for _ in cells) + k * (n - 1)
    return n * n * n - least

