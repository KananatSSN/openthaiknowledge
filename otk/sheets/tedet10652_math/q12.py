"""ข้อ 12 — 9 and 11 stand in the middle.

``check`` tries all ways; n lists the numbers."""
from itertools import permutations

PARAMS = {'n': (1, 3, 5, 7, 9, 11)}
ANSWER = 56
VARIANTS = [{'n': (1, 3, 5, 7, 9, 13)}]


def solve(n=(1, 3, 5, 7, 9, 11)):
    return sum(n) + sum(sorted(n)[-2:])


def check(n=(1, 3, 5, 7, 9, 11)):
    return max(sum((a, b, d, e)) + sum((b, c, e, f)) for a, b, c, d, e, f in permutations(n))

