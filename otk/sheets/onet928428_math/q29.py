"""ข้อ 29 — Twice the sum is 130 plus the shared number, so the shared number is even; 24 gives 154/2 = 77.

``check`` tries every order; first is the 24."""
from itertools import permutations

PARAMS = {'first': 24}
ANSWER = 77
VARIANTS = [{'first': 25}]


def solve(first=24):
    s = 5 * first + 10
    return (s + min(c for c in range(first, first + 5) if (s + c) % 2 == 0)) // 2


def check(first=24):
    best = None
    for a, c, b, d, e in permutations(range(first, first + 5)):
        if a + c + b == c + d + e:
            best = min(best or 10 ** 9, a + b + c)
    return best

