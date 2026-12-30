"""ข้อ 21 — 20 counts the middle twice, and 1 + … + 5 = 15.

``check`` tries all ways; s is the sum 10."""
from itertools import permutations

PARAMS = {'s': 10}
ANSWER = 5
VARIANTS = [{'s': 9}]


def solve(s=10):
    return 2 * s - 15


def check(s=10):
    found = {c for a, b, c, d, e in permutations(range(1, 6)) if a + c + e == s and b + c + d == s}
    return found.pop() if len(found) == 1 else None

