"""ข้อ 25 — 2 · 5! = 240 in the row and 4! = 24 round the circle.

``check`` lists both kinds."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 6}
ANSWER = 216
VARIANTS = [{'n': 4}, {'n': 8}]


def solve(n=6):
    return 2 * factorial(n - 1) - factorial(n - 2)


def check(n=6):
    row = sum(abs(p.index(0) - p.index(1)) == 1 for p in permutations(range(n)))
    ring = sum(p[n // 2 - 1] == 1 for p in permutations(range(1, n)))      # 0 fixed at place 0
    return row - ring
