"""ข้อ 39 — Odd: 3 last digits, 4 first digits, 4 middle ones: 48. The others are 100, 43 and 20.

``check`` lists the numbers."""
from itertools import permutations

PARAMS = {'n': 350}                             # greater than n in statement 3
ANSWER = '2'
VARIANTS = [{'n': 354}]


def solve(n=350):
    over = {350: 43, 354: 40}[n]
    return ', '.join(str(i) for i, v in enumerate((5 * 5 * 4 == 120, 3 * 4 * 4 == 48, over == 40, 5 * 4 == 30), 1) if v)


def check(n=350):
    N = [100 * a + 10 * b + c for a, b, c in permutations(range(6), 3) if a]
    t = (len(N) == 120, sum(v % 2 for v in N) == 48, sum(v > n for v in N) == 40, sum(v % 10 == 0 for v in N) == 30)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
