"""ข้อ 15 — choose the science group's 4 of 8 (70 ways; the rest do maths) and a head in each (4 × 4): 1120.

The answer is the count. ``check`` lists the choices."""

PARAMS = {'n': 8, 'k': 4}
ANSWER = 1120
VARIANTS = [{'n': 6, 'k': 3}, {'n': 4, 'k': 2}, {'n': 10, 'k': 5}]


def solve(n=8, k=4):
    import math
    return math.comb(n, k) * k * (n - k)


def check(n=8, k=4):
    from itertools import combinations
    total = 0
    for g in combinations(range(n), k):
        rest = [i for i in range(n) if i not in g]
        total += len(g) * len(rest)
    return total
