"""ข้อ 30 — 11x + 2y = 45 gives 36.

``check`` tries the pairs; n is the largest number."""
from itertools import combinations

PARAMS = {'n': 9}
ANSWER = 36
VARIANTS = [{'n': 8}]


def solve(n=9):
    total = n * (n + 1) // 2
    fit = [10 * x + y for x in range(1, n + 1) for y in range(1, n + 1) if x != y and 11 * x + 2 * y == total]
    return fit[0] if len(fit) == 1 else None


def check(n=9):
    fit = set()
    for left in combinations(range(1, n + 1), n - 2):
        x, y = set(range(1, n + 1)) - set(left)
        fit |= {v for v in (10 * x + y, 10 * y + x) if v == sum(left)}
    return fit.pop() if len(fit) == 1 else None
