"""ข้อ 28 — The corners count twice: 3S = 21 + (corners) ≥ 21 + 6, so S = 9 and the mean is 3.

``check`` tries every order; first is the smallest digit."""
from itertools import permutations

PARAMS = {'first': 1}
ANSWER = 3
VARIANTS = [{'first': 2}]


def solve(first=1):
    return (6 * first + 15 + 3 * first + 3) / 9


def check(first=1):
    best = 10 ** 9
    for a, b, c, d, e, f in permutations(range(first, first + 6)):  # corners a, c, e
        if a + b + c == c + d + e == e + f + a:
            best = min(best, a + b + c)
    return best / 3

