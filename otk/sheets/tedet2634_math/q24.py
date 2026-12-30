"""ข้อ 24 — 36 − 8.

``check`` tries all orders of the cards; c lists the cards."""
from itertools import permutations

PARAMS = {'c': (8, 6, 3)}
ANSWER = 28
VARIANTS = [{'c': (7, 5, 2)}]


def solve(c=(8, 6, 3)):
    small, middle, big = sorted(c)
    return 10 * small + middle - big


def check(c=(8, 6, 3)):
    return min(10 * a + b - d for a, b, d in permutations(c))

