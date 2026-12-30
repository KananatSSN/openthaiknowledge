"""ข้อ 29 — The first four throws are free, the fifth is at least 2 and the sixth at least 3: 6⁴ · 5 · 4 = 25920.

``check`` lists all throws; d is the 3."""
from itertools import product

PARAMS = {'d': 3}
ANSWER = 25920
VARIANTS = [{'d': 2}]


def solve(d=3):
    total = 1
    for k in range(1, 7):
        total *= 7 - max(1, k - d)
    return total


def check(d=3):
    return sum(all(x >= k - d for k, x in enumerate(t, 1)) for t in product(range(1, 7), repeat=6))

