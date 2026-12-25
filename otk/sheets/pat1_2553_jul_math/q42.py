"""ข้อ 42 — all ten add to 55, so the two left out add to a multiple of 5: {5, 10}, four pairs like 1 + 4 and four like 2 + 3: 9.

The numbers are 1 to ``n``, all but two are taken, and ``m`` is the 5. ``check`` lists the subsets."""
from itertools import combinations

PARAMS = {'n': 10, 'm': 5}
ANSWER = 9
VARIANTS = [{'n': 9}, {'m': 3}, {'n': 12, 'm': 4}]


def solve(n, m):
    want = n * (n + 1) // 2 % m
    return sum(b % m == (want - a) % m for a in range(1, n + 1) for b in range(a + 1, n + 1))


def check(n, m):
    return sum(sum(c) % m == 0 for c in combinations(range(1, n + 1), n - 2))
