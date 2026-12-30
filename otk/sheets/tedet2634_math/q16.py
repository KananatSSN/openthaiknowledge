"""ข้อ 16 — 59 − 27 = 32.

``check`` tries all orders of the cards; c lists the cards."""
from itertools import permutations

PARAMS = {'c': (32, 59, 27)}
ANSWER = 32
VARIANTS = [{'c': (25, 61, 36)}]


def solve(c=(32, 59, 27)):
    return sorted(c)[1]


def check(c=(32, 59, 27)):
    return max(z for x, y, z in permutations(c) if x - y == z)

