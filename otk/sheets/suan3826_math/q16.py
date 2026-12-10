"""ข้อ 16 — 10 triangles, 5 quadrilaterals and 1 pentagon: 1,800 + 1,800 + 540 = 4,140°.

The answer is the sum. ``check`` lists the subsets."""

PARAMS = {'n': 5}
ANSWER = 4140
VARIANTS = [{'n': 4}, {'n': 6}, {'n': 7}]


def solve(n=5):
    import math
    return sum(math.comb(n, k) * (k - 2) * 180 for k in range(3, n + 1))


def check(n=5):
    from itertools import combinations
    return sum((len(c) - 2) * 180 for k in range(3, n + 1) for c in combinations(range(n), k))
