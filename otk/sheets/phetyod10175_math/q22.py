"""ข้อ 22 — A = {−2, …, 3} has 6 members and B = {3, …, 7} has 5: C(6, 3) · C(5, 3) · 3! = 1200.

``check`` lists the domains and the ordered images."""
from itertools import combinations, permutations
from math import comb, factorial

PARAMS = {'c': 12}
ANSWER = 1200
VARIANTS = [{'c': 20}]


def solve(c=12):
    root = next(r for r in range(100) if r * (r + 1) == c)
    return comb(2 * root, 3) * comb(5, 3) * factorial(3)


def check(c=12):
    A = [x for x in range(-50, 51) if x * x - x - c < 0]
    B = [x for x in range(1, 51) if x ** 3 - 4 * x * x - 39 * x + 126 <= 0]
    return sum(1 for _ in combinations(A, 3)) * sum(1 for _ in permutations(B, 3))
