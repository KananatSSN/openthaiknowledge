"""ข้อ 27 — 53 × 7.

``check`` writes the products as sums; c lists the cards."""
from itertools import permutations

PARAMS = {'c': [3, 5, 7]}
ANSWER = 371
VARIANTS = [{'c': [3, 5, 8]}]


def solve(c=[3, 5, 7]):
    return max((10 * a + b) * d for a, b, d in permutations(c))


def check(c=[3, 5, 7]):
    a, b, d = sorted(c)
    return max(10 * d * b + d * a, 10 * d * b + a * b, 10 * a * d + b * d)

