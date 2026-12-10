"""ข้อ 34 — frog 1 makes 6 north in jumps of 1 or 2 and frog 2 makes 5 east, in the same number of jumps n: n = 3 (1·3), 4 (6·4),
5 (5·1): 32 ways.

The answer is the count. ``solve`` uses binomials; ``check`` lists the jump sequences."""

PARAMS = {'d1': 6, 'd2': 5}
ANSWER = 32
VARIANTS = [{'d1': 4}, {'d2': 6}, {'d1': 8, 'd2': 7}]


def solve(d1=6, d2=5):
    from math import comb
    ways = lambda d, n: comb(n, d - n) if 0 <= d - n <= n else 0
    return sum(ways(d1, n) * ways(d2, n) for n in range(1, max(d1, d2) + 1))


def check(d1=6, d2=5):
    from itertools import product
    cnt = lambda d, n: sum(1 for s in product((1, 2), repeat=n) if sum(s) == d)
    return sum(cnt(d1, n) * cnt(d2, n) for n in range(1, max(d1, d2) + 1))
