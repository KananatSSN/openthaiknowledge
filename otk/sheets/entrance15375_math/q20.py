"""ข้อ 20 — the choices for f(1), …, f(5) are 4, 3, 2, 1, 1, so 24 functions.

``check`` lists all functions from A to A."""
from itertools import product

PARAMS = {'n': 5, 'gap': 1}
ANSWER = 24
VARIANTS = [{'n': 4}, {'n': 6}, {'gap': 0}]


def solve(n=5, gap=1):
    total = 1
    for x in range(1, n + 1):
        total *= 1 + max(0, n - x - gap)
    return total


def check(n=5, gap=1):
    return sum(all(y == x or y > x + gap for x, y in enumerate(f, 1)) for f in product(range(1, n + 1), repeat=n))
