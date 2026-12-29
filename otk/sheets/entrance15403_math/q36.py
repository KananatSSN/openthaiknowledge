"""ข้อ 36 — C(5, 3)² = 100 choices, each with 2!·3! seatings.

``check`` lists the seatings and counts turned ones once."""
from itertools import permutations
from math import comb, factorial

PARAMS = {'n': 5}                               # girls, and as many boys
ANSWER = 1200
VARIANTS = [{'n': 4}]


def solve(n=5):
    return comb(n, 3) ** 2 * factorial(2) * factorial(3)


def check(n=5):
    seen = set()
    for g in permutations(range(n), 3):
        for b in permutations(range(n, 2 * n), 3):
            ring = [v for p in zip(g, b) for v in p]
            k = ring.index(min(ring))
            seen.add(tuple(ring[k:] + ring[:k]))
    return len(seen)
